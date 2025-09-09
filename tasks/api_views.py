from rest_framework import viewsets, permissions
from rest_framework.authentication import TokenAuthentication
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsAssignedUserOrReadOnly
from rest_framework.permissions import IsAuthenticated


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()         # Add this line
    serializer_class = TaskSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsAssignedUserOrReadOnly]

    def get_queryset(self):
        return Task.objects.filter(assigned_to=self.request.user)

    def perform_create(self, serializer):
        serializer.save(assigned_to=self.request.user)
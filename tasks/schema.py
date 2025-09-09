import graphene
from graphene_django import DjangoObjectType
from .models import Task
from .serializers import TaskSerializer
from graphene_django.rest_framework.mutation import SerializerMutation

class TaskType(DjangoObjectType):
    class Meta:
        model = Task
        fields = ('id', 'title', 'status', 'created_at', 'assigned_to')

class Query(graphene.ObjectType):
    my_tasks = graphene.List(TaskType)

    def resolve_my_tasks(self, info):
        user = info.context.user
        if user.is_anonymous:
            raise Exception("Authentication required")
        return Task.objects.filter(assigned_to=user)

class CreateTask(SerializerMutation):
    class Meta:
        serializer_class = TaskSerializer

    @classmethod
    def perform_mutate(cls, serializer, info):
        serializer.save(assigned_to=info.context.user)
        return cls(errors=None, **serializer.data)

class Mutation(graphene.ObjectType):
    create_task = CreateTask.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
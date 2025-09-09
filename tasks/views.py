from django.shortcuts import render

# Create your views here.
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import authentication_classes, permission_classes, api_view
from rest_framework.permissions import IsAuthenticated
from django.views.decorators.csrf import csrf_exempt
from graphene_django.views import GraphQLView
from .schema import schema

@csrf_exempt
@api_view(["GET", "POST"])
@authentication_classes((TokenAuthentication,))
@permission_classes((IsAuthenticated,))
def graphql_view(request):
    view = GraphQLView.as_view(graphiql=True, schema=schema)
    return view(request._request)
from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from api.models import *

from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated

from rest_framework.response import Response
from api.serializer import RegisterCustomerAppSerializer


# from cugl.custom_log_handler import logException
# Create your views here.


class RegisterCustomerAppGenerics(ModelViewSet):
    permission_classes = (AllowAny, )
    serializer_class = RegisterCustomerAppSerializer
    http_method_names = ['post']
    def create(self, request, *args, **kwargs):
        try:
            serialized_data = self.serializer_class(data = request.data)
            if serialized_data.is_valid():
                user = UserMaster.objects.filter(username = request.data['crm_number'].upper()).last()
                
                # print(user_login.errors)
                # print(user_login.data,'asfjafhagfjhegfhegf')
                try:
                    subject="Registration Successful!"
                    message = "Hello, your registration on CUGL Care App is successful."
                    
                except Exception as e:
                    pass
                context={'status':True,"message":"Registrated Successfully"}
                return Response(context,status=status.HTTP_200_OK)
            else:
                context={'status':False,'message':serialized_data.errors}
                return Response(context,status=status.HTTP_200_OK)
        except Exception as e:
            context = {'status': False, 'message': str(e)}
            # logException(e)
            return Response(context, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
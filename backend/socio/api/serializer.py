from rest_framework import serializers
from api.models import UserMaster
from django.contrib.auth.hashers import make_password
from django.db import transaction


class RegisterCustomerAppSerializer(serializers.ModelSerializer):

    mail = serializers.EmailField(required=False,allow_blank=True)
    customer_name = serializers.CharField(required=True)
    mobile = serializers.CharField(required = True)
    password = serializers.CharField(required=True)

    class Meta:
        model = UserMaster
        fields = ['mail','customer_name','mobile',"password"]

    def validate(self, attrs):
        with transaction.atomic():
            check_customer_code = UserMaster.objects.filter(username = attrs['email']).exists()
            if check_customer_code:
                raise serializers.ValidationError({'error':"Customer already exists"})
            
            customer = UserMaster()
            customer.email = attrs.get('mail',None)
            customer.full_name = attrs.get('customer_name',None)
            customer.mobile_number = attrs.get('mobile',None)
            customer.password = make_password(attrs['password'])
            
            
            customer.save()
            return attrs
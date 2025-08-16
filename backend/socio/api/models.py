from django.db import models
from django.db import models
# Create your models here.

from django.contrib.auth.models import  AbstractBaseUser
from api.manager import CustomUserManager
# Create your models here.

class UserMaster(AbstractBaseUser):
    full_name = models.CharField(max_length=250,null=True,blank=True)
    username = models.CharField(max_length=250,unique=True)
    email = models.EmailField(max_length=250,null=True, blank=True)
    mobile_number = models.CharField(max_length=16,null=True,blank=True,unique=True)
    password = models.CharField(max_length=100, null=True, blank=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_logged_in=models.BooleanField(default=False)
     
    otp = models.CharField(max_length=4,null=True,blank=True)
    otp_expiry = models.DateTimeField(null=True,blank=True)
    
    reset_password = models.BooleanField(default=False,null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    created_by = models.CharField(max_length=100,null=True,blank=True)
    created_on = models.DateTimeField(auto_now_add=True, blank=True,null=True)
    updated_on = models.DateTimeField(auto_now=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    class Meta:
        db_table = "user_master"
        indexes = [
            models.Index(fields=['email','mobile_number']),
        ]
 

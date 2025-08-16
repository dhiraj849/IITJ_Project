from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import RegisterCustomerAppGenerics

router = DefaultRouter()
# router.register('login', CNGFAQGenerics,basename='faq')
router.register('customer_registration',RegisterCustomerAppGenerics,basename="customer_registration") # Verify OTP and register customer

urlpatterns = [
    path('',include(router.urls))
]
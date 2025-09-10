from django.urls import path
from Payment.views import payment

urlpatterns = [
    path('payment/', payment)
]
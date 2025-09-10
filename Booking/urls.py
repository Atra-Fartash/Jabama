from django.urls import path
from Booking.views import reservation

urlpatterns = [
    path('reservation/', reservation)
]
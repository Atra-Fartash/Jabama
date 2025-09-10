from django.urls import path
from Accommodation.views import product_list_json

urlpatterns = [
    path('accommodation/', product_list_json)
]
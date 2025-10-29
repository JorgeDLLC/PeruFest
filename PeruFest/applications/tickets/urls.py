from django.urls import path
from . import views
app_name = "tickets"

urlpatterns = [
    path("my-orders/", views.my_orders, name="my_orders"),
]

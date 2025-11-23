from django.urls import path
from . import views

app_name = "tickets"

urlpatterns = [
    path("checkout/<int:event_id>/", views.checkout, name="checkout"),
    path("my-orders/", views.my_orders, name="my_orders"),
]

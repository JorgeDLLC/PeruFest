from django.urls import path
from . import views

app_name = "payments"

urlpatterns = [
    path("<int:order_id>/method/", views.select_method, name="method"),
    path("<int:order_id>/card/", views.card_form, name="card_form"),
    path("<int:order_id>/success/", views.payment_success, name="success"),
    path("<int:order_id>/ticket.pdf", views.ticket_pdf, name="ticket_pdf"),
]

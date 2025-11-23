from django.db import models
from applications.tickets.models import Order

class Payment(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="payment")
    provider = models.CharField(max_length=50, default="mock")
    status = models.CharField(max_length=20, default="PENDING")  # PENDING/PAID/FAILED
    reference = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

from django.shortcuts import render
from .models import Order

def my_orders(request):
    orders = Order.objects.filter(user=request.user) if request.user.is_authenticated else []
    return render(request, "tickets/my_orders.html", {"orders": orders})

from django.shortcuts import render
import json
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from applications.events.models import Event, Session
from .models import Order, OrderItem, TicketType
import base64, io
from datetime import timedelta
import qrcode
from django.utils import timezone

@login_required
def checkout(request, event_id):
    if request.method != "POST":
        return redirect("events:detail", pk=event_id)

    event = get_object_or_404(Event, pk=event_id)
    session_id = request.POST.get("session_id")
    items_json = request.POST.get("items_json", "[]")

    session = get_object_or_404(Session, pk=session_id, event=event)
    items = json.loads(items_json)

    order = Order.objects.create(user=request.user, session=session)

    for it in items:
        tt = TicketType.objects.get(event=event, name=it["ticket_type_name"])
        qty = int(it["quantity"])
        if qty > 0:
            OrderItem.objects.create(order=order, ticket_type=tt, quantity=qty)

    return redirect("payments:method", order_id=order.id)

def my_orders(request):
    orders = (
        Order.objects
        .filter(user=request.user)
        .select_related("session__event")
        .prefetch_related("items__ticket_type")
        .order_by("-created_at")
    )

    today = timezone.localdate()
    cutoff = today - timedelta(days=1)  # "antes de ayer" => < cutoff

    orders_ctx = []
    for o in orders:
        # fecha de referencia = fecha de sesión si existe, si no, created_at
        ref_date = o.session.starts_at.date() if o.session else o.created_at.date()
        is_past = ref_date < cutoff

        # total
        items = list(o.items.all())
        total = sum([it.subtotal() for it in items])

        # QR solo para órdenes activas
        qr_b64 = None
        if not is_past:
            qr_data = f"PERUFEST|ORDER={o.id}|TOKEN={o.qr_token}"
            qr_img = qrcode.make(qr_data)
            buf = io.BytesIO()
            qr_img.save(buf, format="PNG")
            qr_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

        orders_ctx.append({
            "order": o,
            "items": items,
            "total": total,
            "ref_date": ref_date,
            "is_past": is_past,
            "qr_b64": qr_b64,
        })

    return render(request, "tickets/my_orders.html", {
        "orders_ctx": orders_ctx,
        "cutoff": cutoff,
    })
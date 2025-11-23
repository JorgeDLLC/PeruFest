import io, uuid
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.utils import timezone

from applications.tickets.models import Order, OrderItem

import qrcode
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A6
from reportlab.lib.utils import ImageReader

@login_required
def select_method(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)

    if request.method == "POST":
        method = request.POST.get("method")
        order.payment_method = method
        order.save()
        return redirect("payments:card_form", order_id=order.id)

    return render(request, "payments/method.html", {"order": order})


@login_required
def card_form(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)

    if request.method == "POST":
        # Aquí no procesamos pago real todavía (mock).
        # Solo marcamos como pagado y generamos ref.
        order.paid = True
        order.payment_ref = f"TX-{uuid.uuid4().hex[:10].upper()}"
        order.save()

        return redirect("payments:success", order_id=order.id)

    return render(request, "payments/card_form.html", {"order": order})


@login_required
def payment_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    if not order.paid:
        return redirect("payments:method", order_id=order.id)

    items = order.items.select_related("ticket_type")
    total = sum([it.subtotal() for it in items])

    return render(request, "payments/success.html", {
        "order": order,
        "items": items,
        "total": total
    })


@login_required
def ticket_pdf(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    if not order.paid:
        raise Http404("Orden no pagada")

    items = order.items.select_related("ticket_type")
    total = sum([it.subtotal() for it in items])

    # ---------- QR (ROBUSTO) ----------
    qr_data = f"PERUFEST|ORDER={order.id}|TOKEN={order.qr_token}"
    qr_img = qrcode.make(qr_data)

    qr_buffer = io.BytesIO()
    qr_img.save(qr_buffer, format="PNG")  # ✅ lo guardamos como PNG real
    qr_buffer.seek(0)
    qr_reader = ImageReader(qr_buffer)    # ✅ reportlab sí lo abre así

    # ---------- PDF ----------
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A6)
    w, h = A6

    y = h - 20
    c.setFont("Helvetica-Bold", 14)
    c.drawString(20, y, "PeruFest · E-Ticket")

    y -= 20
    c.setFont("Helvetica", 9)
    c.drawString(20, y, f"Orden: #{order.id}")
    y -= 12
    c.drawString(20, y, f"Fecha: {timezone.localtime(order.created_at).strftime('%d/%m/%Y %H:%M')}")
    y -= 12
    c.drawString(20, y, f"Comprador: {order.user.get_full_name() or order.user.username}")
    y -= 12
    c.drawString(20, y, f"Pago ref: {order.payment_ref or '-'}")
    y -= 18

    if order.session:
        ev = order.session.event
        c.setFont("Helvetica-Bold", 10)
        c.drawString(20, y, ev.title)
        y -= 12
        c.setFont("Helvetica", 9)
        c.drawString(20, y, f"Sesión: {order.session.starts_at.strftime('%d/%m/%Y %H:%M')}")
        y -= 14

    c.setFont("Helvetica-Bold", 9)
    c.drawString(20, y, "Entradas:")
    y -= 10

    c.setFont("Helvetica", 9)
    for it in items:
        line = f"{it.quantity}x {it.ticket_type.name}   S/ {it.ticket_type.price}"
        c.drawString(24, y, line)
        y -= 10

    y -= 6
    c.setFont("Helvetica-Bold", 10)
    c.drawString(20, y, f"Total: S/ {total:.2f}")

    # ✅ QR al pie
    c.drawImage(qr_reader, w - 90, 20, 70, 70, mask="auto")
    c.setFont("Helvetica", 7)
    c.drawString(w - 92, 12, "QR de validación")

    c.showPage()
    c.save()

    buffer.seek(0)
    filename = f"PeruFest_Ticket_{order.id}.pdf"
    return FileResponse(buffer, as_attachment=True, filename=filename)

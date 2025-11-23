from django.contrib import admin
from django.utils.html import mark_safe
from django.forms import BaseInlineFormSet
from django.core.exceptions import ValidationError
from applications.accounts.models import ArtistProfile
from .models import Event, Session, Participation
from applications.tickets.models import TicketType  # tu estructura con applications/


# -------- Inlines --------
class SessionInline(admin.TabularInline):
    model = Session
    extra = 1
    fields = ("starts_at", "ends_at")
    ordering = ("starts_at",)

class ParticipationInline(admin.TabularInline):
    model = Participation
    extra = 1
    autocomplete_fields = ("artist",)
    fields = ("artist", "status", "created_at")
    readonly_fields = ("created_at",)
    
class TicketTypeInlineFormSet(BaseInlineFormSet):
    """
    Valida:
    1) precios > 0
    2) stock >= 0
    3) stock total <= aforo del venue (si hay venue y capacidad).
    """
    def clean(self):
        super().clean()

        total_stock = 0

        for form in self.forms:
            if not form.cleaned_data or form.cleaned_data.get("DELETE"):
                continue

            name = form.cleaned_data.get("name")
            price = form.cleaned_data.get("price")
            stock = form.cleaned_data.get("stock") or 0

            if price is None or price <= 0:
                raise ValidationError(f"El precio del ticket '{name}' debe ser mayor a 0.")
            if stock < 0:
                raise ValidationError(f"El stock del ticket '{name}' no puede ser negativo.")

            total_stock += stock

        # ---- Validación contra aforo ----
        # self.instance = Event padre
        event = self.instance
        venue = getattr(event, "venue", None)

        # Ajusta el nombre del campo si tu Venue usa otro (ej: "capacity_total")
        capacity = getattr(venue, "capacity", None) if venue else None

        if capacity is not None and total_stock > capacity:
            raise ValidationError(
                f"El stock total de tickets ({total_stock}) excede el aforo del local ({capacity})."
            )


class TicketTypeInline(admin.TabularInline):
    model = TicketType
    formset = TicketTypeInlineFormSet
    extra = 1
    fields = ("name", "price", "stock", "is_active")
    ordering = ("name",)


# -------- Event Admin --------
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "venue",
        "venue_capacity",   # ✅ aforo visible en listado
        "start_date",
        "end_date",
        "published",
        "poster_thumb",
    )
    list_filter = ("published", "start_date", "venue")
    search_fields = ("title", "summary", "venue__name")
    ordering = ("-start_date",)
    list_editable = ("published",)
    autocomplete_fields = ("venue", "organizer")
    date_hierarchy = "start_date"

    fieldsets = (
        ("Información principal", {
            "fields": ("title", "summary", "organizer", "venue", "venue_capacity_display")
        }),
        ("Fechas", {
            "fields": ("start_date", "end_date")
        }),
        ("Multimedia", {
            "fields": ("poster", "poster_preview")
        }),
        ("Publicación", {
            "fields": ("published",)
        }),
    )

    readonly_fields = ("poster_preview", "venue_capacity_display")
    inlines = [SessionInline, TicketTypeInline, ParticipationInline]

    # ---- Aforo en formulario (readonly) ----
    def venue_capacity_display(self, obj):
        if obj.venue and getattr(obj.venue, "capacity", None) is not None:
            return f"{obj.venue.capacity} personas"
        return "—"
    venue_capacity_display.short_description = "Aforo del local"

    # ---- Aforo en listado ----
    def venue_capacity(self, obj):
        if obj.venue and getattr(obj.venue, "capacity", None) is not None:
            return obj.venue.capacity
        return "—"
    venue_capacity.short_description = "Aforo"
    venue_capacity.admin_order_field = "venue__capacity"

    # ---- Poster preview ----
    def poster_preview(self, obj):
        if obj.poster:
            return mark_safe(
                f"<img src='{obj.poster.url}' style='max-height:220px;border-radius:10px;'/>"
            )
        return "Sin póster"
    poster_preview.short_description = "Vista previa del póster"

    def poster_thumb(self, obj):
        if obj.poster:
            return mark_safe(
                f"<img src='{obj.poster.url}' style='height:50px;border-radius:6px;'/>"
            )
        return "—"
    poster_thumb.short_description = "Póster"

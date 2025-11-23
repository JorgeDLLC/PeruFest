from django.contrib import admin
from .models import User, ArtistProfile

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("username", "email")
@admin.register(ArtistProfile)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ("display_name", "participation_count", "is_public")
    search_fields = ("display_name", "user__username")
    list_filter = ("is_public",)
    ordering = ("-participation_count", "display_name")
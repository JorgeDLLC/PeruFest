from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import ArtistProfile
from django import forms

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")  # agrega los que quieras

class BecomeArtistForm(forms.ModelForm):
    class Meta:
        model = ArtistProfile
        fields = [
            "display_name", "photo", "bio",
            "instagram", "facebook", "tiktok",
            "youtube", "spotify", "website",
            "is_public"
        ]
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 4}),
        }
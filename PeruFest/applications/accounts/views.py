from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import ArtistProfile
from .forms import CustomUserCreationForm
from django.contrib import messages
from .forms import BecomeArtistForm
from .models import ArtistProfile

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("events:home")
    else:
        form = CustomUserCreationForm()
    return render(request, "accounts/register.html", {"form": form})

def artist_list(request):
    artists = ArtistProfile.objects.filter(is_public=True).order_by("-participation_count", "display_name")
    return render(request, "artists/list.html", {"artists": artists})

def artist_detail(request, pk):
    artist = get_object_or_404(ArtistProfile, pk=pk, is_public=True)
    return render(request, "accounts/artists/detail.html", {"artist": artist})

@login_required
def become_artist(request):
    # si ya tiene perfil, lo editamos (flujo libre / autogestión)
    profile, created = ArtistProfile.objects.get_or_create(
        user=request.user,
        defaults={"display_name": request.user.get_full_name() or request.user.username}
    )

    if request.method == "POST":
        form = BecomeArtistForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()

            # marcar usuario como artista
            if not request.user.is_artist:
                request.user.is_artist = True
                request.user.save(update_fields=["is_artist"])

            messages.success(request, "¡Tu perfil de artista fue creado/actualizado!")
            return redirect("accounts:artist_detail", pk=profile.id)
    else:
        form = BecomeArtistForm(instance=profile)

    return render(request, "accounts/become_artist.html", {
        "form": form,
        "profile": profile
    })

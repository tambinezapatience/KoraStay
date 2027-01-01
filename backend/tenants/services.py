from django.db import transaction

from .models import Hotel, HotelBranding
from .selectors import get_branding, get_hotel


@transaction.atomic
def create_hotel(*, name: str, slug: str) -> Hotel:
    hotel = Hotel.objects.create(name=name, slug=slug)
    HotelBranding.objects.create(hotel=hotel)
    return hotel


@transaction.atomic
def update_branding(hotel_id: int, **changes) -> HotelBranding:
    hotel = get_hotel(hotel_id)
    branding = get_branding(hotel.id)
    allowed = {
        "primary_color", "secondary_color", "accent_color", "background_color",
        "surface_color", "typography", "assistant_name",
        "assistant_avatar_object_key", "welcome_message", "logo_object_key",
    }
    for key, value in changes.items():
        if key in allowed:
            setattr(branding, key, value)
    branding.branding_version += 1
    branding.full_clean()
    branding.save()
    return branding

from django.core.exceptions import ObjectDoesNotExist

from .models import Hotel, HotelBranding


class TenantNotFound(Exception):
    pass


def get_hotel(hotel_id: int) -> Hotel:
    try:
        return Hotel.objects.get(pk=hotel_id)
    except (Hotel.DoesNotExist, ValueError, TypeError) as exc:
        raise TenantNotFound("Hotel not found") from exc


def get_branding(hotel_id: int) -> HotelBranding:
    hotel = get_hotel(hotel_id)
    try:
        return HotelBranding.objects.select_related("hotel").get(hotel=hotel)
    except HotelBranding.DoesNotExist as exc:
        raise TenantNotFound("Branding not found") from exc

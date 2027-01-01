from ninja import Router, Schema

from core.api import api, error_response
from .selectors import TenantNotFound, get_branding
from .services import create_hotel, update_branding


router = Router(tags=["Hotels"])


class HotelCreateSchema(Schema):
    name: str
    slug: str


class HotelSchema(Schema):
    id: int
    name: str
    slug: str
    is_active: bool


class BrandingSchema(Schema):
    hotel_id: int
    primary_color: str
    secondary_color: str
    accent_color: str
    background_color: str
    surface_color: str
    typography: str
    assistant_name: str
    assistant_avatar_object_key: str
    welcome_message: str
    branding_version: int
    logo_object_key: str


class BrandingUpdateSchema(Schema):
    primary_color: str | None = None
    secondary_color: str | None = None
    accent_color: str | None = None
    background_color: str | None = None
    surface_color: str | None = None
    typography: str | None = None
    assistant_name: str | None = None
    assistant_avatar_object_key: str | None = None
    welcome_message: str | None = None
    logo_object_key: str | None = None


def branding_payload(branding) -> dict:
    return {
        "hotel_id": branding.hotel_id,
        "primary_color": branding.primary_color,
        "secondary_color": branding.secondary_color,
        "accent_color": branding.accent_color,
        "background_color": branding.background_color,
        "surface_color": branding.surface_color,
        "typography": branding.typography,
        "assistant_name": branding.assistant_name,
        "assistant_avatar_object_key": branding.assistant_avatar_object_key,
        "welcome_message": branding.welcome_message,
        "branding_version": branding.branding_version,
        "logo_object_key": branding.logo_object_key,
    }


@router.post("", response={201: HotelSchema})
def create_hotel_route(request, payload: HotelCreateSchema):
    try:
        hotel = create_hotel(name=payload.name, slug=payload.slug)
    except Exception:
        return error_response(request, "CONFLICT", "The hotel could not be created.", 409)
    return 201, hotel


@router.get("/{hotel_id}/branding", response=BrandingSchema)
def get_branding_route(request, hotel_id: int):
    try:
        branding = get_branding(hotel_id)
    except TenantNotFound:
        return error_response(request, "HOTEL_NOT_FOUND", "Hotel branding was not found.", 404)
    return branding_payload(branding)


@router.put("/{hotel_id}/branding", response=BrandingSchema)
def update_branding_route(request, hotel_id: int, payload: BrandingUpdateSchema):
    try:
        branding = update_branding(hotel_id, **payload.dict(exclude_unset=True))
    except TenantNotFound:
        return error_response(request, "HOTEL_NOT_FOUND", "Hotel branding was not found.", 404)
    except Exception as exc:
        if hasattr(exc, "message_dict"):
            return error_response(request, "VALIDATION_ERROR", "Branding validation failed.", 422, exc.message_dict)
        return error_response(request, "VALIDATION_ERROR", "Branding validation failed.", 422)
    return branding_payload(branding)


api.add_router("/hotels", router)

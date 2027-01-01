import pytest
from django.core.exceptions import ValidationError

from .models import Hotel
from .services import create_hotel, update_branding
from .selectors import get_branding, TenantNotFound


@pytest.mark.django_db
def test_two_hotels_have_isolated_branding():
    first = create_hotel(name="Aster Hotel", slug="aster")
    second = create_hotel(name="Bamboo Hotel", slug="bamboo")

    first_branding = update_branding(first.id, primary_color="#112233", assistant_name="Aster")
    second_branding = update_branding(second.id, primary_color="#445566", assistant_name="Bamboo")

    assert get_branding(first.id).primary_color == "#112233"
    assert get_branding(second.id).primary_color == "#445566"
    assert first_branding.assistant_name != second_branding.assistant_name


@pytest.mark.django_db
def test_cross_tenant_missing_branding_fails_safely():
    with pytest.raises(TenantNotFound):
        get_branding(999999)


@pytest.mark.django_db
def test_invalid_color_is_rejected():
    hotel = create_hotel(name="Color Hotel", slug="color-hotel")
    with pytest.raises(ValidationError):
        update_branding(hotel.id, primary_color="red")

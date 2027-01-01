from django.core.validators import RegexValidator
from django.db import models
from django.db.models import CheckConstraint, Q


HEX_COLOR = RegexValidator(
    regex=r"^#[0-9A-Fa-f]{6}$",
    message="Use a six-digit hexadecimal CSS color.",
)


class Hotel(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=80, unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class HotelBranding(models.Model):
    hotel = models.OneToOneField(
        Hotel,
        on_delete=models.CASCADE,
        related_name="branding",
    )
    logo_object_key = models.CharField(max_length=1024, blank=True)
    primary_color = models.CharField(max_length=7, default="#1F4E79", validators=[HEX_COLOR])
    secondary_color = models.CharField(max_length=7, default="#E2E8F0", validators=[HEX_COLOR])
    accent_color = models.CharField(max_length=7, default="#D97706", validators=[HEX_COLOR])
    background_color = models.CharField(max_length=7, default="#FFFFFF", validators=[HEX_COLOR])
    surface_color = models.CharField(max_length=7, default="#F8FAFC", validators=[HEX_COLOR])
    typography = models.CharField(max_length=200, default="Inter")
    assistant_name = models.CharField(max_length=100, default="Kora")
    assistant_avatar_object_key = models.CharField(max_length=1024, blank=True)
    welcome_message = models.CharField(max_length=500, default="Welcome to our hotel.")
    branding_version = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            CheckConstraint(
                condition=Q(branding_version__gte=1),
                name="hotel_branding_version_positive",
            ),
        ]

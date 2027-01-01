from django.db import migrations, models
import django.core.validators
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Hotel",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=200)),
                ("slug", models.SlugField(max_length=80, unique=True)),
                ("is_active", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ("name",)},
        ),
        migrations.CreateModel(
            name="HotelBranding",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("logo_object_key", models.CharField(blank=True, max_length=1024)),
                ("primary_color", models.CharField(default="#1F4E79", max_length=7, validators=[django.core.validators.RegexValidator(message="Use a six-digit hexadecimal CSS color.", regex="^#[0-9A-Fa-f]{6}$")])),
                ("secondary_color", models.CharField(default="#E2E8F0", max_length=7, validators=[django.core.validators.RegexValidator(message="Use a six-digit hexadecimal CSS color.", regex="^#[0-9A-Fa-f]{6}$")])),
                ("accent_color", models.CharField(default="#D97706", max_length=7, validators=[django.core.validators.RegexValidator(message="Use a six-digit hexadecimal CSS color.", regex="^#[0-9A-Fa-f]{6}$")])),
                ("background_color", models.CharField(default="#FFFFFF", max_length=7, validators=[django.core.validators.RegexValidator(message="Use a six-digit hexadecimal CSS color.", regex="^#[0-9A-Fa-f]{6}$")])),
                ("surface_color", models.CharField(default="#F8FAFC", max_length=7, validators=[django.core.validators.RegexValidator(message="Use a six-digit hexadecimal CSS color.", regex="^#[0-9A-Fa-f]{6}$")])),
                ("typography", models.CharField(default="Inter", max_length=200)),
                ("assistant_name", models.CharField(default="Kora", max_length=100)),
                ("assistant_avatar_object_key", models.CharField(blank=True, max_length=1024)),
                ("welcome_message", models.CharField(default="Welcome to our hotel.", max_length=500)),
                ("branding_version", models.PositiveIntegerField(default=1)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("hotel", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="branding", to="tenants.hotel")),
            ],
            options={
                "constraints": [models.CheckConstraint(condition=models.Q(("branding_version__gte", 1)), name="hotel_branding_version_positive")],
            },
        ),
    ]

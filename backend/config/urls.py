from django.urls import path
from core.api import api
import tenants.api  # Register tenant routes on the existing NinjaAPI instance.

urlpatterns = [path("api/v1/", api.urls)]

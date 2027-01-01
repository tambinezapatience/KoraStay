from django.core.cache import cache


class CacheNamespaces:
    HEALTH = "korastay:health"
    BRANDING = "korastay:branding"
    IDEMPOTENCY = "korastay:idempotency"


def get_tenant_branding(hotel_id: int):
    key = f"{CacheNamespaces.BRANDING}:{hotel_id}"
    return cache.get(key)


def set_tenant_branding(hotel_id: int, value: dict, timeout: int = 300) -> None:
    cache.set(f"{CacheNamespaces.BRANDING}:{hotel_id}", value, timeout=timeout)


def invalidate_tenant_branding(hotel_id: int) -> None:
    cache.delete(f"{CacheNamespaces.BRANDING}:{hotel_id}")

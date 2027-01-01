import io

import pytest
from django.core.cache import cache

from .cache import CacheNamespaces, invalidate_tenant_branding, set_tenant_branding, get_tenant_branding
from .storage import InMemoryStorage, StorageError, tenant_object_key
from .tasks import claim_idempotency, jittered_retry_delay


def test_tenant_object_key_has_tenant_prefix():
    key = tenant_object_key(hotel_id=42, category="branding", filename="logo (1).png")
    assert key.startswith("hotels/42/branding/")
    assert " " not in key


def test_storage_upload_metadata_download_and_delete():
    storage = InMemoryStorage()
    uploaded = storage.upload(
        key="hotels/1/branding/logo.png",
        stream=io.BytesIO(b"logo"),
        content_type="image/png",
        size=4,
    )
    assert uploaded.size == 4
    assert storage.metadata(key=uploaded.key).content_type == "image/png"
    url = storage.signed_download_url(key=uploaded.key, expires_seconds=60)
    assert "expires=60" in url
    storage.delete(key=uploaded.key)
    with pytest.raises(StorageError):
        storage.metadata(key=uploaded.key)


def test_signed_url_expiry_is_bounded():
    storage = InMemoryStorage()
    storage.upload(key="hotels/1/doc.txt", stream=io.BytesIO(b"x"), content_type="text/plain", size=1)
    with pytest.raises(StorageError):
        storage.signed_download_url(key="hotels/1/doc.txt", expires_seconds=901)


def test_branding_cache_is_namespaced_and_invalidateable(settings):
    cache.clear()
    set_tenant_branding(7, {"assistant_name": "Nadia"}, timeout=30)
    assert get_tenant_branding(7)["assistant_name"] == "Nadia"
    invalidate_tenant_branding(7)
    assert get_tenant_branding(7) is None


def test_idempotency_claim_is_duplicate_safe(settings):
    cache.clear()
    assert claim_idempotency("task-123", ttl_seconds=60) is True
    assert claim_idempotency("task-123", ttl_seconds=60) is False


def test_retry_limit_jitter_is_bounded():
    assert 0 < jittered_retry_delay(1) < 3

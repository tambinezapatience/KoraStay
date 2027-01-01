import random

from celery import Task
from django.core.cache import cache


class KoraStayTask(Task):
    autoretry_for = ()
    retry_backoff = True
    retry_backoff_max = 600
    retry_jitter = True
    max_retries = 5

    def before_start(self, task_id, args, kwargs):
        context = kwargs.pop("_context", None) or {}
        self.request.korastay_context = context


def claim_idempotency(key: str, ttl_seconds: int = 24 * 60 * 60) -> bool:
    if not key:
        raise ValueError("Idempotency key is required")
    return cache.add(f"korastay:idempotency:{key}", "claimed", timeout=ttl_seconds)


def jittered_retry_delay(attempt: int) -> float:
    return min(2 ** attempt, 600) * (0.75 + random.random() * 0.5)

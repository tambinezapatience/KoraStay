import re
import uuid

from django.utils.deprecation import MiddlewareMixin

from core.observability import correlation_id

VALID_REQUEST_ID = re.compile(r"^[A-Za-z0-9._~-]{8,128}$")


class CorrelationIdMiddleware(MiddlewareMixin):
    def process_request(self, request):
        incoming = request.headers.get("X-Correlation-ID", "")
        request_id = incoming if VALID_REQUEST_ID.fullmatch(incoming) else str(uuid.uuid4())
        request.correlation_id = request_id
        correlation_id.set(request_id)

    def process_response(self, request, response):
        response["X-Correlation-ID"] = getattr(request, "correlation_id", str(uuid.uuid4()))
        correlation_id.set(None)
        return response

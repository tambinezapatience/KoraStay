from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from .auth import RequestContext, verify_internal_token
from .config import settings
from .providers.base import ProviderError, ProviderRequest
from .providers.router import ProviderRouter

router = APIRouter(prefix="/ai/v1", tags=["AI"])

router_instance = ProviderRouter(
    settings.gemini_api_key,
    settings.gemini_default_model,
    settings.groq_api_key,
    settings.groq_default_model,
    settings.provider_retry_limit,
)


class GenerateRequest(BaseModel):
    message: str = Field(min_length=1, max_length=10000)
    provider: str = "gemini"
    model: str | None = None
    hotel_id: int | None = Field(default=None, ge=1)
    branch_id: int | None = Field(default=None, ge=1)
    data_classification: str = "internal"


class UsageResponse(BaseModel):
    input_tokens: int | None = None
    output_tokens: int | None = None


class GenerateResponse(BaseModel):
    text: str
    provider: str
    model: str
    usage: UsageResponse
    latency_ms: int
    correlation_id: str | None


@router.post("/generate", response_model=GenerateResponse)
async def generate(payload: GenerateRequest, context: RequestContext = Depends(verify_internal_token)):
    if payload.hotel_id is not None and payload.hotel_id != context.hotel_id:
        raise HTTPException(status_code=403, detail="Hotel context is not verified")
    if payload.branch_id is not None and payload.branch_id != context.branch_id:
        raise HTTPException(status_code=403, detail="Branch context is not verified")
    if payload.data_classification not in {"internal", "public"}:
        raise HTTPException(status_code=422, detail="Unsupported data classification")
    provider = payload.provider
    model = payload.model
    if model is None:
        model = settings.gemini_default_model if provider == "gemini" else settings.groq_default_model
    try:
        response = router_instance.generate_with_safe_fallback(
            provider,
            ProviderRequest(
                prompt=payload.message,
                model=model,
                timeout_seconds=settings.provider_timeout_seconds,
                data_classification=payload.data_classification,
            ),
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except ProviderError as exc:
        status = 429 if exc.kind.value in {"rate_limit", "quota"} else 502
        raise HTTPException(status_code=status, detail={"code": exc.kind.value, "message": str(exc)}) from exc
    return GenerateResponse(
        text=response.text,
        provider=response.provider,
        model=response.model,
        usage=UsageResponse(
            input_tokens=response.usage.input_tokens,
            output_tokens=response.usage.output_tokens,
        ),
        latency_ms=response.latency_ms,
        correlation_id=context.correlation_id,
    )

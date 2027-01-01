import json
import time
from dataclasses import dataclass

import jwt
from fastapi import Depends, Header, HTTPException

from .config import settings


@dataclass(frozen=True)
class RequestContext:
    correlation_id: str | None
    actor_identity: str | None
    hotel_id: int | None
    branch_id: int | None


class InternalCredentialError(HTTPException):
    pass


def _secret_for_token(token: str) -> str:
    try:
        unverified = jwt.decode(
            token,
            options={"verify_signature": False, "verify_aud": False, "verify_exp": False},
        )
    except jwt.PyJWTError as exc:
        raise InternalCredentialError(status_code=401, detail="Missing or invalid service credential") from exc
    kid = unverified.get("kid")
    keys = json.loads(settings.internal_service_keys or "{}")
    if kid:
        secret = keys.get(kid)
        if not secret:
            raise InternalCredentialError(status_code=401, detail="Invalid service credential key")
        return secret
    if not settings.internal_service_token_secret:
        raise InternalCredentialError(status_code=401, detail="Service credential is not configured")
    return settings.internal_service_token_secret


def verify_internal_token(
    authorization: str | None = Header(default=None, alias="Authorization"),
    x_correlation_id: str | None = Header(default=None, alias="X-Correlation-ID"),
) -> RequestContext:
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing service credential")
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing service credential")
    token = authorization.removeprefix("Bearer ").strip()
    try:
        secret = _secret_for_token(token)
        claims = jwt.decode(
            token,
            secret,
            algorithms=["HS256"],
            issuer=settings.internal_service_issuer,
            audience=settings.internal_service_audience,
            leeway=0,
        )
    except jwt.ExpiredSignatureError as exc:
        raise HTTPException(status_code=401, detail="Service credential has expired") from exc
    except jwt.InvalidAudienceError as exc:
        raise HTTPException(status_code=401, detail="Invalid service credential audience") from exc
    except jwt.InvalidIssuerError as exc:
        raise HTTPException(status_code=401, detail="Invalid service credential issuer") from exc
    except jwt.PyJWTError as exc:
        raise HTTPException(status_code=401, detail="Invalid service credential") from exc
    return RequestContext(
        correlation_id=x_correlation_id or claims.get("correlation_id"),
        actor_identity=claims.get("sub"),
        hotel_id=claims.get("hotel_id"),
        branch_id=claims.get("branch_id"),
    )

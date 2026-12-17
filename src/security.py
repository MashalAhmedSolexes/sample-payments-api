"""API key check and request limit."""

import hmac
import math
import time
from collections import deque

from fastapi import Header

from . import config
from .errors import ApiError

_recent_requests: deque[float] = deque()


def check_request(authorization: str | None = Header(default=None)) -> None:
    scheme, _, key = (authorization or "").partition(" ")
    if scheme.lower() != "bearer" or not hmac.compare_digest(key.strip().encode(), config.API_KEY.encode()):
        raise ApiError(401, "unauthorized", "Missing or invalid API key.", {"WWW-Authenticate": "Bearer"})

    now = time.monotonic()
    while _recent_requests and now - _recent_requests[0] >= 60:
        _recent_requests.popleft()
    if len(_recent_requests) >= config.REQUESTS_PER_MINUTE:
        wait = math.ceil(60 - (now - _recent_requests[0]))
        raise ApiError(429, "rate_limited", "Too many requests.", {"Retry-After": str(wait)})
    _recent_requests.append(now)

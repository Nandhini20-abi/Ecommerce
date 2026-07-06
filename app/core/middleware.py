import time
import logging

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from celery import Celery
from redis import Redis

from app.config import settings


logger = logging.getLogger("commercex_telemetry")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

celery_app = Celery(
    "commercex_tasks",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

redis_connection = Redis.from_url(settings.REDIS_URL)


class TelemetryAndRateLimitingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next) -> Response:

        ip = request.client.host if request.client else "unknown"

        rate_limit_key = f"ratelimit:{ip}"

        try:
            hits = redis_connection.incr(rate_limit_key)

            if hits == 1:
                redis_connection.expire(rate_limit_key, 60)

            # 120 requests per minute
            if hits > 120:
                return Response(
                    content='{"detail":"Rate limit exceeded"}',
                    status_code=429,
                    media_type="application/json"
                )

        except Exception as e:
            logger.error(f"Cache pipeline issue: {str(e)}")

        start_time = time.time()

        response = await call_next(request)

        latency = time.time() - start_time

        logger.info(
            f"Route {request.url.path} executed in "
            f"{latency:.4f}s with status {response.status_code}"
        )

        return response
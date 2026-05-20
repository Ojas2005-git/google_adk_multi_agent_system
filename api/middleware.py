import time
import logging
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from observability.tracing import get_tracer

logger = logging.getLogger(__name__)
tracer = get_tracer(__name__)

class RequestTracingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        with tracer.start_as_current_span(f"{request.method} {request.url.path}") as span:
            span.set_attribute("http.method", request.method)
            span.set_attribute("http.url", str(request.url))
            
            try:
                response = await call_next(request)
                process_time = time.time() - start_time
                response.headers["X-Process-Time"] = str(process_time)
                span.set_attribute("http.status_code", response.status_code)
                return response
            except Exception as e:
                logger.error(f"Request failed: {str(e)}", exc_info=True)
                span.record_exception(e)
                span.set_attribute("http.status_code", 500)
                return JSONResponse(
                    status_code=500,
                    content={"detail": "Internal Server Error"}
                )

class RateLimitingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Redis rate limiting initialization goes here if it's IP based.
        # Individual routes use dependencies for user-based rate limiting.
        response = await call_next(request)
        return response

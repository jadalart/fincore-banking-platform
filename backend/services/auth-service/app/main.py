import logging

from fastapi import FastAPI, HTTPException

from app.config import settings
from app.routes import router as auth_router
from shared.exceptions import http_exception_handler
from shared.logging_config import configure_logging

configure_logging(settings.service_name)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="FinCore Authentication Service",
    description="Authentication and authorization APIs for FinCore Banking Platform",
    version=settings.api_version,
)

app.add_exception_handler(
    HTTPException,
    http_exception_handler,
)

app.include_router(auth_router)


@app.get("/health", tags=["Health"])
async def health_check():
    logger.info("Health check requested")

    return {
        "status": "healthy",
        "service": settings.service_name,
        "environment": settings.environment,
    }


from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

from shared.exceptions import http_exception_handler


error_app = FastAPI()

error_app.add_exception_handler(
    HTTPException,
    http_exception_handler,
)


@error_app.get("/test-error")
async def raise_not_found():
    raise HTTPException(
        status_code=404,
        detail="User not found",
    )


client = TestClient(error_app)


def test_http_exception_handler():
    response = client.get("/test-error")

    assert response.status_code == 404
    assert response.json() == {
        "success": False,
        "error": {
            "code": "HTTP_ERROR",
            "message": "User not found",
        },
    }

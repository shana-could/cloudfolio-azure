import json
import sys
from pathlib import Path
from unittest.mock import patch

import azure.functions as func

BACKEND_DIR = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND_DIR))

import function_app


def make_request(data=None, raw_body=None):
    body = raw_body if raw_body is not None else json.dumps(data).encode("utf-8")

    return func.HttpRequest(
        method="POST",
        url="http://localhost/api/contact",
        headers={"Content-Type": "application/json"},
        params={},
        route_params={},
        body=body,
    )


def response_json(response):
    return json.loads(response.get_body().decode("utf-8"))


def test_health_check_returns_healthy():
    request = func.HttpRequest(
        method="GET",
        url="http://localhost/api/health",
        headers={},
        params={},
        route_params={},
        body=b"",
    )

    response = function_app.health_check(request)

    assert response.status_code == 200
    assert response_json(response)["status"] == "healthy"
    assert response_json(response)["application"] == "CloudFolio Backend"


def test_contact_rejects_missing_fields():
    request = make_request({"name": "Test User", "email": "test@example.com"})

    response = function_app.submit_contact(request)

    assert response.status_code == 400
    assert response_json(response)["error"] == "All fields are required."


def test_contact_rejects_invalid_email():
    request = make_request({
        "name": "Test User",
        "email": "invalid-email",
        "message": "Test message",
    })

    response = function_app.submit_contact(request)

    assert response.status_code == 400
    assert response_json(response)["error"] == "Please enter a valid email address."


def test_contact_accepts_valid_submission(monkeypatch):
    monkeypatch.delenv("AZURE_STORAGE_CONNECTION_STRING", raising=False)
    monkeypatch.delenv("AzureWebJobsStorage", raising=False)

    request = make_request({
        "name": "Test User",
        "email": "test@example.com",
        "message": "Automated test submission",
    })

    with patch.object(function_app, "save_to_local") as mock_save:
        response = function_app.submit_contact(request)

    assert response.status_code == 201
    assert response_json(response)["message"] == "Your message was received successfully."

    mock_save.assert_called_once()

    saved_submission = mock_save.call_args.args[0]
    assert saved_submission["name"] == "Test User"
    assert saved_submission["email"] == "test@example.com"
    assert saved_submission["message"] == "Automated test submission"
    assert "submitted_at" in saved_submission

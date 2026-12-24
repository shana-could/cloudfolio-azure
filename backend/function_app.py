import json
import os
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path

import azure.functions as func
from azure.core.exceptions import ResourceExistsError
from azure.storage.blob import BlobServiceClient

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


def save_to_local(submission):
    data_dir = Path(__file__).parent / "data"
    data_dir.mkdir(exist_ok=True)

    file_path = data_dir / "contact_messages.json"

    existing = []
    if file_path.exists():
        existing = json.loads(file_path.read_text(encoding="utf-8"))

    existing.append(submission)

    file_path.write_text(
        json.dumps(existing, indent=2),
        encoding="utf-8"
    )


def save_to_azure_blob(submission, connection_string):
    container_name = os.getenv(
        "CONTACT_STORAGE_CONTAINER",
        "contact-messages"
    )

    blob_service = BlobServiceClient.from_connection_string(
        connection_string
    )

    container_client = blob_service.get_container_client(container_name)

    try:
        container_client.create_container()
    except ResourceExistsError:
        pass

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    blob_name = f"contact-{timestamp}-{uuid.uuid4().hex}.json"

    blob_client = container_client.get_blob_client(blob_name)

    blob_client.upload_blob(
        json.dumps(submission, indent=2),
        overwrite=False,
        content_type="application/json"
    )


@app.route(route="contact", methods=["POST"])
def submit_contact(req: func.HttpRequest) -> func.HttpResponse:
    try:
        data = req.get_json()

        if not isinstance(data, dict):
            return func.HttpResponse(
                json.dumps({"error": "Invalid request data."}),
                status_code=400,
                mimetype="application/json"
            )

        name = str(data.get("name", "")).strip()
        email = str(data.get("email", "")).strip()
        message = str(data.get("message", "")).strip()

        if not name or not email or not message:
            return func.HttpResponse(
                json.dumps({"error": "All fields are required."}),
                status_code=400,
                mimetype="application/json"
            )

        if len(name) > 100 or len(email) > 254 or len(message) > 3000:
            return func.HttpResponse(
                json.dumps({"error": "Input exceeds the allowed length."}),
                status_code=400,
                mimetype="application/json"
            )

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return func.HttpResponse(
                json.dumps({"error": "Please enter a valid email address."}),
                status_code=400,
                mimetype="application/json"
            )

        submission = {
            "name": name,
            "email": email,
            "message": message,
            "submitted_at": datetime.now(timezone.utc).isoformat()
        }

        connection_string = (
            os.getenv("AZURE_STORAGE_CONNECTION_STRING")
            or os.getenv("AzureWebJobsStorage")
        )

        if connection_string:
            save_to_azure_blob(submission, connection_string)
        else:
            save_to_local(submission)

        return func.HttpResponse(
            json.dumps({
                "message": "Your message was received successfully."
            }),
            status_code=201,
            mimetype="application/json"
        )

    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON request."}),
            status_code=400,
            mimetype="application/json"
        )

    except Exception:
        return func.HttpResponse(
            json.dumps({"error": "Unable to process your message."}),
            status_code=500,
            mimetype="application/json"
        )


@app.route(route="health", methods=["GET"])
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(
        json.dumps({
            "status": "healthy",
            "application": "CloudFolio Backend"
        }),
        status_code=200,
        mimetype="application/json"
    )

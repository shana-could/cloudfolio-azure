
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import azure.functions as func

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


@app.route(route="contact", methods=["POST"])
def submit_contact(req: func.HttpRequest) -> func.HttpResponse:
    try:
        data = req.get_json()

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

        # Local development storage.
        # We will replace this with Azure Blob Storage integration
        # when your Azure account becomes available.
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

        return func.HttpResponse(
            json.dumps({"message": "Your message was received successfully."}),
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

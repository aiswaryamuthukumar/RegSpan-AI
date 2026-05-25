from googleapiclient.discovery import build

import base64

from app.services.gmail.gmail_auth import (
    authenticate_gmail
)

from app.services.extraction.classifier_service import (
    is_hackathon_email
)

from app.services.extraction.extractor_service import (
    extract_hackathon_data
)

from app.services.state.state_engine import (
    build_hackathon_state
)


def extract_email_body(payload):

    body = ""

    # MULTIPART EMAILS

    if "parts" in payload:

        for part in payload["parts"]:

            mime_type = part.get(
                "mimeType"
            )

            data = part.get(
                "body",
                {}
            ).get("data")

            if (
                mime_type == "text/plain"
                and data
            ):

                decoded_data = base64.urlsafe_b64decode(
                    data
                ).decode(
                    "utf-8",
                    errors="ignore"
                )

                body += decoded_data

    # SINGLE PART EMAILS

    else:

        data = payload.get(
            "body",
            {}
        ).get("data")

        if data:

            body = base64.urlsafe_b64decode(
                data
            ).decode(
                "utf-8",
                errors="ignore"
            )

    return body


def fetch_emails():

    creds = authenticate_gmail()

    service = build(
        "gmail",
        "v1",
        credentials=creds
    )

    results = service.users().messages().list(
        userId="me",
        maxResults=10
    ).execute()

    messages = results.get(
        "messages",
        []
    )

    email_data = []

    for msg in messages:

        txt = service.users().messages().get(
            userId="me",
            id=msg["id"]
        ).execute()

        headers = txt["payload"]["headers"]

        subject = ""
        sender = ""

        for header in headers:

            if header["name"] == "Subject":

                subject = header["value"]

            if header["name"] == "From":

                sender = header["value"]

        snippet = txt.get(
            "snippet",
            ""
        )

        email_body = extract_email_body(
            txt["payload"]
        )

        if is_hackathon_email(
            subject,
            sender,
            snippet
        ):

            structured_data = extract_hackathon_data(
                subject,
                sender,
                email_body
            )

            email_data.append(
                structured_data
            )

    final_state = build_hackathon_state(
        email_data
    )

    return final_state
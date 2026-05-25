from app.services.ai.gemini_service import (
    extract_with_ai
)


def extract_hackathon_data(
    subject,
    sender,
    snippet
):

    return extract_with_ai(
        subject,
        sender,
        snippet
    )
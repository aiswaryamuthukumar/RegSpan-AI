
import google.generativeai as genai

import os
import json

from dotenv import load_dotenv


# LOAD ENV VARIABLES

load_dotenv()


# CONFIGURE GEMINI

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)


# LOAD MODEL

model = genai.GenerativeModel(
    "gemini-3.1-flash-lite"
)


def extract_with_ai(
    subject,
    sender,
    snippet
):

    prompt = f"""
    You are an AI system that extracts
    hackathon participation information
    from emails.

    EMAIL DETAILS:

    Subject: {subject}

    Sender: {sender}

    Snippet: {snippet}

    Extract the following:

    - hackathon_name
    - platform
    - event_type
    - status
    - hackathon_url

    RULES:

    1. Return ONLY valid JSON
    2. Do NOT explain anything
    3. event_type should be one of:
       - registration
       - submission
       - reminder
       - update
       - shortlist
       - deadline
       - general

    4. status should usually be:
       ACTIVE

    5. If URL is not available,
       return null

    Example Output:

    {{
      "hackathon_name": "Google Gemini QuizOff 2026",
      "platform": "Unstop",
      "event_type": "registration",
      "status": "ACTIVE",
      "hackathon_url": "https://unstop.com/..."
    }}
    """

    response = model.generate_content(
        prompt
    )

    text = response.text.strip()

    # REMOVE MARKDOWN FORMATTING

    text = text.replace(
        "```json",
        ""
    )

    text = text.replace(
        "```",
        ""
    )

    # CONVERT TO PYTHON DICTIONARY

    return json.loads(text)


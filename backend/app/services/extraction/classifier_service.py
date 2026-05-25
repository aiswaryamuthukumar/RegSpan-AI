HACKATHON_KEYWORDS = [
    "hackathon",
    "registration",
    "submission",
    "shortlisted",
    "deadline",
    "devfolio",
    "unstop",
    "mlh",
    "buildathon",
    "prototype",
    "ppt round"
]

HACKATHON_SENDERS = [
    "unstop",
    "devfolio",
    "mlh"
]


def is_hackathon_email(subject, sender, snippet):

    text = f"{subject} {sender} {snippet}".lower()

    for keyword in HACKATHON_KEYWORDS:
        if keyword in text:
            return True

    for platform in HACKATHON_SENDERS:
        if platform in text:
            return True

    return False
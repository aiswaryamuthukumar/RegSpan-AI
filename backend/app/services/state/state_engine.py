def build_hackathon_state(email_data):

    hackathons = {}

    for item in email_data:

        name = item.get(
            "hackathon_name"
        )

        if not name:
            continue

        # CREATE NEW ENTRY

        if name not in hackathons:

            hackathons[name] = {

                "hackathon_name": name,

                "platform": item.get(
                    "platform"
                ),

                "latest_event": item.get(
                    "event_type"
                ),

                "status": item.get(
                    "status"
                ),

                "hackathon_url": item.get(
                    "hackathon_url"
                )
            }

        else:

            # UPDATE EXISTING ENTRY

            hackathons[name][
                "latest_event"
            ] = item.get(
                "event_type"
            )

            hackathons[name][
                "status"
            ] = item.get(
                "status"
            )

            hackathons[name][
                "hackathon_url"
            ] = item.get(
                "hackathon_url"
            )

    return list(
        hackathons.values()
    )
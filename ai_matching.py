from datetime import datetime


# Red-cell donor compatibility
COMPATIBLE_DONORS = {
    "A+": ["A+", "A-", "O+", "O-"],
    "A-": ["A-", "O-"],
    "B+": ["B+", "B-", "O+", "O-"],
    "B-": ["B-", "O-"],
    "AB+": ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
    "AB-": ["A-", "B-", "AB-", "O-"],
    "O+": ["O+", "O-"],
    "O-": ["O-"]
}


def calculate_match_score(
    donor_blood_group,
    required_blood_group,
    donor_city,
    required_city,
    available,
    last_donation_date,
    urgency="Normal"
):

    # Check blood compatibility
    compatible_groups = COMPATIBLE_DONORS.get(
        required_blood_group, []
    )

    if donor_blood_group not in compatible_groups:
        return 0

    score = 40

    # Availability
    if available != 1:
        return 0

    score += 20

    # Same city
    if donor_city.strip().lower() == required_city.strip().lower():
        score += 20

    # Donation history
    try:

        last_date = datetime.strptime(
            last_donation_date,
            "%Y-%m-%d"
        )

        days_since_donation = (
            datetime.today() - last_date
        ).days

        if days_since_donation >= 90:
            score += 15

        elif days_since_donation >= 60:
            score += 10

        elif days_since_donation >= 30:
            score += 5

    except (ValueError, TypeError):
        pass

    # Emergency priority
    if urgency == "Critical":
        score += 5

    elif urgency == "Urgent":
        score += 3

    return min(score, 100)
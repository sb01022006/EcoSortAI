# rewards.py

eco_points = {
    "Plastic": 5,
    "Paper": 4,
    "Glass": 6,
    "Metal": 8,
    "Cardboard": 4,
    "Trash": 1
}


def calculate_points(waste_type):

    return eco_points.get(waste_type, 0)


def get_badge(total_points):

    if total_points >= 500:
        return "🌎 Climate Champion"

    elif total_points >= 250:
        return "♻️ Recycling Hero"

    elif total_points >= 100:
        return "🌱 Green Warrior"

    elif total_points >= 50:
        return "🍀 Eco Starter"

    else:
        return "🌿 Beginner"
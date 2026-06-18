# sustainability.py

carbon_data = {
    "Plastic": 2.3,
    "Paper": 1.8,
    "Glass": 1.2,
    "Metal": 3.5,
    "Cardboard": 1.5,
    "Trash": 0.2
}

water_data = {
    "Plastic": 25,
    "Paper": 40,
    "Glass": 15,
    "Metal": 30,
    "Cardboard": 20,
    "Trash": 0
}

energy_data = {
    "Plastic": 10,
    "Paper": 8,
    "Glass": 5,
    "Metal": 15,
    "Cardboard": 6,
    "Trash": 1
}


def get_carbon_saved(waste_type):
    return carbon_data.get(waste_type, 0)


def get_water_saved(waste_type):
    return water_data.get(waste_type, 0)


def get_energy_saved(waste_type):
    return energy_data.get(waste_type, 0)


def get_sustainability_score(confidence):

    score = int(confidence * 100)

    if score > 90:
        level = "Excellent"

    elif score > 75:
        level = "Good"

    elif score > 60:
        level = "Average"

    else:
        level = "Needs Improvement"

    return score, level
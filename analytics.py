# analytics.py

def initialize_analytics():

    return {

        "Plastic": 0,
        "Paper": 0,
        "Glass": 0,
        "Metal": 0,
        "Cardboard": 0,
        "Trash": 0
    }


def update_analytics(data, waste_type):

    data[waste_type] += 1

    return data


def get_total_scans(data):

    return sum(data.values())
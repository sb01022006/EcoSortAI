# recycling_centers.py

def get_recycling_centers(waste_type):

    centers = {

        "Plastic": [
            "Green Earth Recycling Center",
            "Eco Plastic Recovery Hub"
        ],

        "Paper": [
            "Paper Recycling Station",
            "Green Paper Collection Center"
        ],

        "Glass": [
            "Glass Recovery Facility",
            "City Glass Recycling Unit"
        ],

        "Metal": [
            "Metal Scrap Processing Center",
            "Urban Metal Recycling Facility"
        ],

        "Cardboard": [
            "Cardboard Recovery Station",
            "Eco Packaging Recycling Hub"
        ],

        "Trash": [
            "Municipal Waste Processing Facility"
        ]
    }

    return centers.get(waste_type, [])
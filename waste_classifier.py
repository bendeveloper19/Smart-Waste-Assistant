
def recommend_bin(material):

    material = material.lower().strip()

    waste_rules = {
        "plastic": {
            "bin": "Dry recyclable waste",
            "instruction": "Keep the plastic clean and dry before recycling."
        },

        "glass": {
            "bin": "Glass recycling collection",
            "instruction": "Keep glass separate and place broken glass in a rigid, safely marked container."
        },

        "metal": {
            "bin": "Metal recyclable waste",
            "instruction": "Keep the metal item separate for recycling."
        },

        "carton": {
            "bin": "Paper and cardboard recycling",
            "instruction": "Keep the carton clean and dry."
        },

        "medical": {
            "bin": "Biomedical waste collection",
            "instruction": "Do not put medical waste in ordinary household recycling. Follow authorised biomedical waste disposal procedures."
        },

        "unknown": {
            "bin": "Manual identification required",
            "instruction": "The material could not be identified reliably. Please check it manually."
        }
    }

    return waste_rules.get(
        material,
        waste_rules["unknown"]
    )

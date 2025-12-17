from typing import Any

def validate_ingredients(ingredients: str) -> str:
    valid_elements = ["fire", "water", "earth", "air"]
    # Check if at least one element in the ingredients
    if any(elem in ingredients for elem in valid_elements):
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"

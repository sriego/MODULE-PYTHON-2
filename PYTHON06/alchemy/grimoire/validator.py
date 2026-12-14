def validate_ingredients(ingredients: str) -> str:
    if (ingredients.__contains__("fire")
        or ingredients.__contains__("water")
        or ingredients.__contains__("earth")
            or ingredients.__contains__("air")):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"

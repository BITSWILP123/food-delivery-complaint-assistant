def classify_complaint(text):

    text = text.lower()

    if "missing" in text:
        return "missing_item"

    elif "wrong" in text:
        return "wrong_item"

    elif "damaged" in text:
        return "damaged_food"

    elif "late" in text:
        return "late_delivery"

    return "general"

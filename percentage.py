def percent(part, whole):
    if whole == 0:
        raise ValueError("целое не может быть нулём")
    return part / whole * 100

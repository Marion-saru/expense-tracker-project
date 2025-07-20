def validate_amount(input_str):
    try:
        return float(input_str)
    except ValueError:
        raise ValueError("Oops! That doesn't look like a number. Please enter digits and optionally a decimal point.")
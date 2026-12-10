def make_sandwich(bread_type, filling, cheese=None, toasted=False):
    """
    make a sandwich with optional cheese and a toasted option

    Args:
        bread_type (str): this is required
        filling (str): this is required
        cheese (str, optional): defaults to None
        toasted (bool, optional): defaults to False
    """
    toasted_str = "toasted " if toasted else ""
    cheese_str = f" and {cheese} cheese" if cheese is not None else ""

    sandwich = f"Making a {toasted_str}{bread_type} sandwich with {filling}{cheese_str}."

    return sandwich

# usage here
sandwich1 = make_sandwich("wheat", "turkey", "cheddar", True)
sandwich2 = make_sandwich("rye", "ham")

print(sandwich1)
print(sandwich2)

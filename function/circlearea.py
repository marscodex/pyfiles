def calculate_diameter_circle(radius: float) -> float:
    """Calculate the diameter of a circle from its radius.

    Args:
        radius: The circle radius as a floating-point number.

    Returns:
        Twice the radius for a valid radius, or -1 for a negative radius.
    """
    if radius < 0:  # Docstring line: Check whether the radius is negative.
        return -1  # Docstring line: Return -1 to indicate an invalid radius.
    return radius * 2  # Docstring line: Multiply the radius by 2 to get the diameter.

# Docstring line: Define the example radius values used for testing.
for r in [7, 2.5, 0, -3, 1000000]:
    # Docstring line: Calculate and display the diameter for the current radius.
    print(f"Radius: {r}, Diameter: {calculate_diameter_circle(r)}")

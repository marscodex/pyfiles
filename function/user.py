def create_user_profile(name, age, occupation="student", interests = "none"):
    """Create a user profile with optional interests.
    Args:
        name (str): The name of the user.
        age (int): The age of the user.
        occupation (str, optional): The occupation of the user. Defaults to "student".
        interests (str, optional): The interests of the user. Defaults to "none".
    Returns:
        dict: A dictionary containing the user's profile information.
    """
    if interests is None:
        interests = []

    profile = {
        "name": name,
        "age": age,
        "occupation": occupation,
        "interests": interests
    }

    return profile

# usage 

user1 = create_user_profile("Alice", 25, "engineer", ["reading", "hiking"])
user2 = create_user_profile("Bob", 18, interests=["gaming", "cooking"])
user3 = create_user_profile("Carol", 30, interests=["Gardening", "Reading"])

print(user1)
print(user2)
print(user3)
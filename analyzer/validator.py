def validate_skills(skills):

    if not isinstance(skills, list):
        raise TypeError("Skills must be a list")

    if not skills:
        raise ValueError("Skills cannot be empty")

    cleaned = []

    for skill in skills:
        if not isinstance(skill, str) or not skill.strip():
            raise ValueError("Invalid skill found")

        cleaned.append(skill.strip())

    return cleaned
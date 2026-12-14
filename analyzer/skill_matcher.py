def compare_skills(candidate_skills, required_skills):

    candidate = {
        skill.casefold() for skill in candidate_skills
    }

    required = {
        skill.casefold() for skill in required_skills
    }

    matched = candidate.intersection(required)
    missing = required.difference(candidate)

    percentage = (
        len(matched) / len(required) * 100
        if required else 0
    )

    return {
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "match_percentage": round(percentage, 2)
    }
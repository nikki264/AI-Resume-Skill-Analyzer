from analyzer.validator import validate_skills
from analyzer.skill_matcher import compare_skills


class ResumeAnalyzer:

    def __init__(self, candidate_name):
        self.candidate_name = candidate_name

    def analyze(self, candidate_skills, required_skills):

        candidate_skills = validate_skills(candidate_skills)
        required_skills = validate_skills(required_skills)

        result = compare_skills(
            candidate_skills,
            required_skills
        )

        result["candidate_name"] = self.candidate_name

        return result
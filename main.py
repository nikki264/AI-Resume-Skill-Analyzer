from analyzer.resume_analyzer import ResumeAnalyzer
from utils.file_handler import (
    load_candidate,
    load_job_skills,
    save_report
)
from utils.statistics import calculate_statistics


def main():

    try:
        candidate = load_candidate("data/candidate.json")

        jobs = load_job_skills("data/job_skills.csv")

        print("\nAVAILABLE JOB ROLES:")

        roles = jobs["job_role"].unique()

        for index, role in enumerate(roles, 1):
            print(index, role)

        selected_role = input(
            "\nEnter your desired job role: "
        ).strip()

        if selected_role.casefold() not in [
            role.casefold() for role in roles
        ]:
            raise ValueError("Invalid job role")

        selected_skills = jobs[
            jobs["job_role"].str.casefold()
            == selected_role.casefold()
        ]["skill"].tolist()

        analyzer = ResumeAnalyzer(candidate["name"])

        result = analyzer.analyze(
            candidate["skills"],
            selected_skills
        )

        result["statistics"] = calculate_statistics(
            result["match_percentage"]
        )

        save_report(result, "reports/analysis.json")

        print("\n----- RESUME ANALYSIS -----")
        print("Candidate:", result["candidate_name"])
        print("Matched:", result["matched_skills"])
        print("Missing:", result["missing_skills"])
        print("Match:", result["match_percentage"], "%")

        print("\nReport saved successfully!")

    except (FileNotFoundError, KeyError, ValueError, TypeError) as error:
        print("Error:", error)

    except Exception as error:
        print("Unexpected error:", error)


if __name__ == "__main__":
    main()
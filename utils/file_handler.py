import json
import pandas as pd


def load_candidate(path):

    with open(path, "r") as file:
        return json.load(file)


def load_job_skills(path):

    return pd.read_csv(path)


def save_report(data, path):

    with open(path, "w") as file:
        json.dump(data, file, indent=4)
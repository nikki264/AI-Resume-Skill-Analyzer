import numpy as np


def calculate_statistics(match_percentage):

    scores = np.array([match_percentage])

    return {
        "average_match": float(np.mean(scores)),
        "highest_match": float(np.max(scores)),
        "lowest_match": float(np.min(scores))
    }
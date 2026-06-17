import json
from pathlib import Path


class TopicClassifier:

    def __init__(self):
        categories_path = Path(__file__).resolve().parent / "categories.json"

        with categories_path.open("r", encoding="utf-8") as f:
            self.categories = json.load(f)

    def classify(self, question):

        question = question.lower()

        scores = {}

        for category, keywords in self.categories.items():

            score = 0

            for word in keywords:

                if word in question:
                    score += 1

            scores[category] = score

        best_category = max(
            scores,
            key=scores.get
        )

        if scores[best_category] == 0:
            return "General Knowledge"

        return best_category
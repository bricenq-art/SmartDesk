
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


KNOWLEDGE_BASE_PATH = (
    Path(__file__).resolve().parent / "data" / "knowledge_base.json"
)

MINIMUM_SIMILARITY = 0.10


class TroubleshootingEngine:
    """Analyze technical issues using NLP similarity matching."""

    def __init__(self):
        with open(KNOWLEDGE_BASE_PATH, encoding="utf-8") as file:
            self.knowledge_base = json.load(file)

        self.vectorizer = TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            lowercase=True,
            sublinear_tf=True
        )
        descriptions = [
            entry["description"]
            for entry in self.knowledge_base
        ]

        self.knowledge_vectors = self.vectorizer.fit_transform(
            descriptions
        )

    def analyze(self, description):
        """Return troubleshooting recommendations for an issue."""

        if not isinstance(description, str):
            raise ValueError("Description must be text.")

        description = description.strip()

        if len(description) < 5:
            raise ValueError(
                "Please enter at least 5 characters."
            )

        if len(description) > 2000:
            raise ValueError(
                "Description cannot exceed 2000 characters."
            )

        user_vector = self.vectorizer.transform([description])

        similarities = cosine_similarity(
            user_vector,
            self.knowledge_vectors
        )[0]

        best_index = int(similarities.argmax())
        similarity_score = float(similarities[best_index])

        if similarity_score < MINIMUM_SIMILARITY:
            return {
                "category": "General Support",
                "priority": "Medium",
                "confidence": round(similarity_score * 100, 1),
                "steps": [
                    "Record any relevant error messages.",
                    "Restart the affected application or device if safe.",
                    "Provide additional details about the issue.",
                    "Contact IT support for further assistance."
                ]
            }

        match = self.knowledge_base[best_index]

        return {
            "category": match["category"],
            "priority": match["priority"],
            "confidence": round(similarity_score * 100, 1),
            "steps": match["steps"]
        }


if __name__ == "__main__":
    engine = TroubleshootingEngine()

    print("SmartDesk AI Troubleshooting Engine")
    print("-----------------------------------")

    description = input("Describe your technical issue: ")

    try:
        result = engine.analyze(description)

        print(f"\nCategory: {result['category']}")
        print(f"Priority: {result['priority']}")
        print(f"Match Score: {result['confidence']}%")

        print("\nRecommended troubleshooting steps:")

        for number, step in enumerate(result["steps"], start=1):
            print(f"{number}. {step}")

    except ValueError as error:
        print(f"Error: {error}")

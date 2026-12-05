
import re


class ComplexityEstimator:

    def estimate(self, query: str) -> dict:
        text = query.lower().strip()
        words = len(text.split())

        high_complexity_patterns = [
            "analyze", "compare", "debug", "architecture",
            "optimize", "prove", "design a system",
            "step by step", "multiple steps", "reasoning"
        ]

        medium_complexity_patterns = [
            "explain", "summarize", "describe",
            "how does", "why", "research", "document"
        ]

        if any(pattern in text for pattern in high_complexity_patterns):
            level = "HIGH"
            score = 0.85

        elif any(pattern in text for pattern in medium_complexity_patterns):
            level = "MEDIUM"
            score = 0.55

        elif words > 35:
            level = "HIGH"
            score = 0.75

        elif words > 12:
            level = "MEDIUM"
            score = 0.45

        else:
            level = "LOW"
            score = 0.20

        return {
            "complexity": level,
            "score": score,
            "word_count": words
        }


if __name__ == "__main__":
    estimator = ComplexityEstimator()

    test_queries = [
        "What is Python?",
        "Explain machine learning",
        "Analyze and optimize a complex AI architecture step by step"
    ]

    for query in test_queries:
        print("\nQuery:", query)
        print("Result:", estimator.estimate(query))

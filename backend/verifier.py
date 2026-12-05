
class ConfidenceChecker:

    UNCERTAINTY_WORDS = [
        "i don't know",
        "i do not know",
        "not sure",
        "uncertain",
        "cannot determine",
        "might be incorrect",
        "insufficient information",
        "i cannot verify"
    ]

    COMPLEXITY_KEYWORDS = [
        "analyze", "design", "architecture", "optimize",
        "debug", "compare", "evaluate", "scalable",
        "advanced", "pipeline", "tradeoff", "strategy"
    ]

    STOP_WORDS = {
        "what", "why", "how", "when", "where", "which",
        "the", "is", "are", "was", "were", "a", "an",
        "and", "or", "to", "of", "in", "on", "for",
        "with", "by", "can", "could", "should", "would",
        "explain", "tell", "about", "please", "does"
    }

    def evaluate(
        self,
        query: str,
        answer: str,
        force_low_confidence: bool = False
    ) -> dict:

        confidence = 0.90
        reasons = []

        query = query.lower().strip()
        answer = answer.lower().strip()

        if not answer or len(answer) < 30:
            confidence -= 0.35
            reasons.append("Response too short")

        if any(word in answer for word in self.UNCERTAINTY_WORDS):
            confidence -= 0.30
            reasons.append("Uncertainty detected")

        query_words = {
            word.strip(".,?!:;()[]{}")
            for word in query.split()
            if len(word) > 3 and word not in self.STOP_WORDS
        }

        answer_words = set(answer.split())

        if query_words:
            overlap = len(query_words & answer_words)
            coverage = overlap / len(query_words)

            if coverage < 0.15:
                confidence -= 0.25
                reasons.append("Low query-answer keyword coverage")

        is_complex = any(
            word in query
            for word in self.COMPLEXITY_KEYWORDS
        )

        if is_complex and len(answer.split()) < 40:
            confidence -= 0.20
            reasons.append("Complex query with short response")

        # Controlled test switch to validate escalation logic.
        if force_low_confidence:
            confidence = 0.30
            reasons.append("Forced low-confidence test")

        confidence = max(0.10, min(confidence, 0.99))

        return {
            "confidence": round(confidence, 2),
            "needs_escalation": confidence < 0.65,
            "reasons": reasons,
            "method": "Heuristic confidence estimation",
            "calibrated_probability": False
        }


if __name__ == "__main__":

    checker = ConfidenceChecker()

    result = checker.evaluate(
        "Analyze advanced AI inference architecture",
        "AI inference architecture processes queries using models and tools."
    )

    print(result)

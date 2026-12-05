
class MetricsTracker:

    def estimate_tokens(self, text: str) -> int:
        # Rough estimate: 1.3 tokens per word
        return int(len(text.split()) * 1.3)

    def calculate(self, query: str, answer: str, complexity: str, escalated: bool):

        input_tokens = self.estimate_tokens(query)
        output_tokens = self.estimate_tokens(answer)

        compute_units = {
            "LOW": 1,
            "MEDIUM": 2,
            "HIGH": 4
        }

        estimated_compute = compute_units.get(complexity, 2)

        if escalated:
            estimated_compute += 4

        return {
            "input_tokens_estimated": input_tokens,
            "output_tokens_estimated": output_tokens,
            "total_tokens_estimated": input_tokens + output_tokens,
            "compute_units_estimated": estimated_compute,
            "escalated": escalated
        }

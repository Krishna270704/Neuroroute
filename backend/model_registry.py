
import os


class ModelRegistry:

    def __init__(self):

        self.models = {
            "FAST": {
                "model_id": os.getenv(
                    "GROQ_FAST_MODEL",
                    "openai/gpt-oss-20b"
                ),
                "description": "Fast, lightweight inference",
                "reasoning": "light"
            },

            "STANDARD": {
                "model_id": os.getenv(
                    "GROQ_STANDARD_MODEL",
                    "openai/gpt-oss-20b"
                ),
                "description": "Knowledge-assisted inference",
                "reasoning": "moderate"
            },

            "ADVANCED": {
                "model_id": os.getenv(
                    "GROQ_ADVANCED_MODEL",
                    "openai/gpt-oss-120b"
                ),
                "description": "Advanced reasoning and verification",
                "reasoning": "high"
            }
        }

    def get_model(self, complexity: str):

        mapping = {
            "LOW": "FAST",
            "MEDIUM": "STANDARD",
            "HIGH": "ADVANCED"
        }

        selected = mapping.get(complexity, "STANDARD")

        return self.models[selected]


if __name__ == "__main__":

    registry = ModelRegistry()

    for level in ["LOW", "MEDIUM", "HIGH"]:
        print(level, "->", registry.get_model(level))

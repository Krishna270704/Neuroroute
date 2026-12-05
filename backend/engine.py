
import os
import requests

from pathlib import Path
from dotenv import load_dotenv


# Load .env from project root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class AIEngine:

    def __init__(self):

        self.api_key = os.getenv("GROQ_API_KEY")

        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-20b"
        )

        self.api_url = (
            "https://api.groq.com/openai/v1/chat/completions"
        )

    def generate(
        self,
        query: str,
        complexity: str,
        context=None,
        model_override=None
    ) -> str:

        if not self.api_key:
            raise RuntimeError(
                "GROQ_API_KEY missing in project .env file"
            )

        # Select strategy
        if complexity == "LOW":

            instruction = (
                "Answer directly and concisely. "
                "Avoid unnecessary reasoning."
            )

        elif complexity == "MEDIUM":

            instruction = (
                "Answer using the provided retrieved knowledge. "
                "Explain clearly. If context is insufficient, "
                "say so and use general knowledge carefully."
            )

        else:

            instruction = (
                "Solve the problem carefully. Break it into steps, "
                "consider alternatives, check your answer for errors, "
                "and provide a comprehensive response."
            )

        context_text = ""

        if context:

            context_text = (
                "\n\nRetrieved Knowledge:\n"
                + "\n".join(context)
            )

        system_prompt = f"""
You are NeuroRoute, an adaptive AI inference engine.

Complexity Level: {complexity}

Execution Strategy:
{instruction}

Provide an accurate, useful answer.
Do not invent facts or claim to have used tools that were not executed.

{context_text}
"""

        selected_model = model_override or self.model

        payload = {
            "model": selected_model,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": query
                }
            ],
            "temperature": 0.3,
            "max_tokens": 600,
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        try:

            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=90
            )

            response.raise_for_status()

            result = response.json()

            answer = result["choices"][0]["message"]["content"]

            if not answer:
                raise RuntimeError("AI returned an empty response")

            return answer

        except requests.exceptions.HTTPError as e:

            error_details = response.text[:1000]

            raise RuntimeError(
                f"Groq API HTTP Error: {response.status_code} "
                f"| {error_details}"
            ) from e

        except requests.exceptions.RequestException as e:

            raise RuntimeError(
                f"Groq API connection error: {e}"
            ) from e

        except (KeyError, IndexError, TypeError) as e:

            raise RuntimeError(
                f"Unexpected AI API response: {e}"
            ) from e


if __name__ == "__main__":

    engine = AIEngine()

    answer = engine.generate(
        "Explain artificial intelligence simply",
        "LOW"
    )

    print(answer)

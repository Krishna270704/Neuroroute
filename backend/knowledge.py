
class KnowledgeRetriever:

    def __init__(self):
        self.documents = [
            {
                "topic": "RAG",
                "content": (
                    "Retrieval Augmented Generation (RAG) retrieves "
                    "relevant documents from a knowledge base and "
                    "provides them as context to an AI language model. "
                    "It can improve factual grounding and use external "
                    "knowledge beyond the model's training data."
                )
            },
            {
                "topic": "AI Inference",
                "content": (
                    "AI inference is the process of using a trained "
                    "machine learning model to generate predictions "
                    "or responses for new input data. Inference "
                    "systems optimize latency, throughput, and cost."
                )
            },
            {
                "topic": "Adaptive Routing",
                "content": (
                    "Adaptive AI routing selects a computational path "
                    "based on query complexity, confidence, resource "
                    "requirements, and task type. Simple queries can "
                    "use lightweight processing while complex tasks "
                    "may require reasoning, tools, and verification."
                )
            },
            {
                "topic": "Confidence Verification",
                "content": (
                    "AI confidence verification evaluates whether "
                    "a generated answer is sufficiently reliable. "
                    "Low-confidence responses may be escalated to "
                    "a more capable model or additional verification."
                )
            }
        ]

    def retrieve(self, query: str, top_k: int = 2):

        query_words = set(query.lower().split())
        results = []

        for document in self.documents:

            text = (
                document["topic"] + " " + document["content"]
            ).lower()

            document_words = set(text.split())

            score = len(query_words.intersection(document_words))

            if score > 0:
                results.append((score, document))

        results.sort(key=lambda item: item[0], reverse=True)

        return [
            item[1]["content"]
            for item in results[:top_k]
        ]


if __name__ == "__main__":

    retriever = KnowledgeRetriever()

    query = "Explain RAG and adaptive AI inference"

    print("Query:", query)
    print("Retrieved Knowledge:")
    print(retriever.retrieve(query))

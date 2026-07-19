from utils.groq_client import GroqClient


class AnswerGenerator:

    def __init__(self):
        self.client = GroqClient()

    def answer(self, summary, question):

        prompt = f"""
Document Summary:

{summary}

Question:

{question}

Answer ONLY using the document summary.
If the answer is not available, say:
"I couldn't find that information in the document."
"""

        return self.client.chat(
            prompt,
            "llama-3.1-8b-instant"
        )
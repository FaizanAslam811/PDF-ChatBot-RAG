from utils.groq_client import GroqClient



class Summarizer:


    def __init__(self):

        self.client = GroqClient()



    def summarize(
        self,
        context
    ):


        if not context:


            return "No document context available."



        prompt = f"""

You are an expert document summarizer.

Create a concise and accurate summary of the provided document content.

Rules:
- Include important facts, names, numbers, dates, and key points.
- Do not add information that is not present.
- Keep the summary easy to understand.


Document Content:

{context}


Summary:

"""



        return self.client.chat(
            prompt,
            "llama-3.3-70b-versatile"
        )
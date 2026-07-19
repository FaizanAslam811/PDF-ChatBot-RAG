import os

from groq import Groq
from dotenv import load_dotenv


load_dotenv()



class GroqClient:


    def __init__(self):


        api_key = os.getenv(
            "GROQ_API_KEY"
        )


        if not api_key:

            raise ValueError(
                "GROQ_API_KEY not found. Add it to .env file."
            )



        self.client = Groq(
            api_key=api_key
        )



    def chat(
        self,
        prompt,
        model
    ):


        try:


            response = self.client.chat.completions.create(

                model=model,


                messages=[

                    {
                        "role": "user",
                        "content": prompt
                    }

                ],


                temperature=0.2,


                max_tokens=1024

            )



            return (
                response
                .choices[0]
                .message
                .content
            )



        except Exception as e:


            return f"LLM Error: {str(e)}"
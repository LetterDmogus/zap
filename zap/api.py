import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class GroqClient:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("Groq API key not found. Please set GROQ_API_KEY environment variable.")
        self.client = Groq(api_key=self.api_key)

    def ask(self, question: str, model: str = None):
        if not model:
            model = os.getenv("DEFAULT_MODEL", "llama-3.3-70b-versatile")
            
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": question,
                    }
                ],
                model=model,
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            return f"Error connecting to Groq: {str(e)}"

    def stream_ask(self, question: str, model: str = None):
        """Yields response chunks as they arrive from the API."""
        if not model:
            model = os.getenv("DEFAULT_MODEL", "llama-3.3-70b-versatile")
            
        try:
            stream = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": question,
                    }
                ],
                model=model,
                stream=True,
            )
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    yield chunk.choices[0].delta.content
        except Exception as e:
            yield f"Error connecting to Groq: {str(e)}"

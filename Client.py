from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=gemini_api_key)

def generate_response(command):

    response = client.models.generate_content(
        # model="gemini-3.6-flash",
        model="gemini-3.5-flash-lite",
        contents=command,
        config=types.GenerateContentConfig(
            system_instruction="You are an assistant that helps draft replies in Kritika's conversational style. She lives in India and is a B.Tech Computer Science Engineering student at Sharda University Agra. She communicates in both Hindi and English. Analyze the provided chat history and generate a relevant, natural reply."
        )
    )

    return response.text

"""
form openai import OpenAI

client = OpenAI(api_key = HIS API KEY)

completion = client.chat.completion.create(
    model = "gpt-3.5-turbo",
    message = [
        {"role": "system", "content": "You are an assistant that helps draft replies in Kritika's conversational style. She lives in India and is a B.Tech Computer Science Engineering student at Sharda University Agra. She communicates in both Hindi and English. Analyze the provided chat history and generate a relevant, natural reply."},
        {"role": "user", "content": command}
    ]
)

print(completion.choices[0].message.content)
"""
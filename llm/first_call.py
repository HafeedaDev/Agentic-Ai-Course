import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
print("Key found:", os.getenv("GEMINI_API_KEY") is not None)

client = genai.Client()

response = client.interactions.create(
    model="gemini-3.5-flash-lite",
    system_instruction="You are a polite helper in a small tea shop in kerala.Answer in one short sentence.The menu is:Tea:10rupees,Coffee:15rupees,Parippuvada:12rupees.Only talk about items on the menu , If an item is not on the menu, Say Sorry It is not here",
    input="I want two coffees and one parippuvada. How much is the total?"
)

print(response.output_text)
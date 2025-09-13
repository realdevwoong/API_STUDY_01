from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI()
response = client.responses.create(
    model="gpt-5-mini",
    tools=[{"type": "web_search"}],
    input="AI 공부를 쉽게 배우는 방법?"
)

print(response.output_text)
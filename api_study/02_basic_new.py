from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI()


response = client.responses.create(
    model="gpt-5",
    reasoning={"effort": "low"},
    input=[
        {
            "role": "developer",
            "content": "you are a programming assistant that helps with questions. try to answer in korean."
        },
        {
            "role": "user",
            "content": "how to study python?"
        }
    ]
)

print(response.output_text)
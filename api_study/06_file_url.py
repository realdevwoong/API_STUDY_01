import os 
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-5",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": "다음 논문을 읽고 요약해줘.",
                },
                {
                    "type": "input_file",
                    "file_url": "https://arxiv.org/pdf/1706.03762",
                },
            ],
        },
    ]
)

print(response.output_text)
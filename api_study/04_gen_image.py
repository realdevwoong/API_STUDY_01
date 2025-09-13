import os 
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
    # This is the default and can be omitted
    api_key=os.environ.get("OPENAI_API_KEY"),
)

response = client.responses.create(
    model="gpt-5",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": "다음 이미지를 보고 이 동물이 무엇인지 맞춰봐.",
                },
                {
                    "type": "input_image",
                    "image_url": "https://cdn.pixabay.com/photo/2020/11/18/17/12/meerkats-5756042_1280.jpg"
                }
            ]
        }
    ]
)

print(response.output_text)
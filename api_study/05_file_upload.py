import os 
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    # This is the default and can be omitted
    api_key=os.environ.get("OPENAI_API_KEY"),
)

file = client.files.create(
    file=open("transformer.pdf", "rb"),
    purpose="user_data"
)
print(file)

response = client.responses.create(
    model="gpt-5",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_file",
                    "file_id": file.id,
                },
                {
                    "type": "input_text",
                    "text": "이 논문을 읽고 요약해줘",
                },
            ]
        }
    ]
)

print(response.output_text)
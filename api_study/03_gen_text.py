import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    # This is the default and can be omitted
    api_key=os.environ.get("OPENAI_API_KEY"),
)

response = client.responses.create(
    model="gpt-5-mini",
    instructions="너는 친절한 조수야. 프로그래밍에 대해 질문을 받으면 친절하게 대답해줘.",
    input="파이썬 공부 어떻게 하지?",
)

print(response.output_text)

# print(response)  # 전체 응답 객체 출력
# print(response.output[1].content[0].text)
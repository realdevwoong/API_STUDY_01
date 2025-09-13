import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
)

response = client.chat.completions.create(
    model="gpt-4", # 또는 사용 가능한 다른 모델
    messages=[
        {"role": "system", "content": "너는 프로그래밍에 대해 다양한 관점으로 조언해주는 AI 조수야."},
        {"role": "user", "content": "파이썬 공부 방법을 알려줘."},
        {"role": "assistant", "content": "파이썬 공부를 시작하는 방법에는 여러 가지가 있습니다. 기초부터 시작하여 온라인 강의, 프로젝트 기반 학습 등을 통해 실력을 키울 수 있습니다."},
        {"role": "user", "content": "개발자, 일반 사용자, 그리고 조수 관점에서 더 자세히 설명해줘."}
    ]
)

print(response.choices[0].message.content)
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

# 개발 관련 도구로 변경
tools = [
    {
        "type": "function",
        "function": {  # OpenAI의 최신 API 형식에 맞게 수정
            "name": "search_documentation",
            "description": "특정 언어나 프레임워크에 대한 프로그래밍 문서 검색",
            "parameters": {
                "type": "object",
                "properties": {
                    "language": {
                        "type": "string",
                        "description": "프로그래밍 언어 또는 프레임워크 예: Python, React, Docker",
                    },
                    "topic": {
                        "type": "string",
                        "description": "검색할 특정 주제 예: '비동기 함수', '상태 관리'",
                    }
                },
                "required": ["language"],
                "additionalProperties": False,
            }
        }
    },
]

response = client.chat.completions.create(  # 올바른 API 메서드로 수정
    model="gpt-5-mini",  # 사용 가능한 모델로 변경
    messages=[  # 최신 API 형식에 맞게 수정
        {"role": "system", "content": "당신은 개발자을 돕는 어시스턴트입니다. 한국어로 대답해줘"},  # 시스템 메시지로 역할 설정
        {"role": "assistant", "content": "파이썬에서 비동기 함수는 'async'와 'await' 키워드를 사용합니다..."},
        {"role": "user", "content": "어떻게 파이썬에서 비동기 함수를 사용하지?"}
    ],
    tools=tools,
    tool_choice="auto"
)

# 응답 출력
print(response.choices[0].message.model_dump_json())
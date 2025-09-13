from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

# 문자열로 벡터 스토어 ID 지정
vector_store_id = "vs_68c529c567c88191860f96da12dc983d"

def ask_question(question):
    response = client.responses.create(
        model="gpt-4o",
        input=question,
        tools=[{
            "type": "file_search",
            "vector_store_ids": [vector_store_id]
        }]
    )
    
    # 두 번째 출력 항목(인덱스 1)이 메시지이고, 
    # 그 안의 content의 첫 번째 항목의 text 속성에 텍스트가 있음
    try:
        return response.output[1].content[0].text
    except (IndexError, AttributeError):
        # 예외 처리: 인덱스가 범위를 벗어나거나 속성이 없는 경우
        print("응답 구조 분석 중 오류 발생, 전체 응답:")
        print(response)
        return "응답을 추출할 수 없습니다."

# 사용자 질문 입력 받기
user_question = input("Transformer 논문에 대해 질문하세요: ")

# 응답 출력
answer = ask_question(user_question)
print("\n답변:")
print(answer)
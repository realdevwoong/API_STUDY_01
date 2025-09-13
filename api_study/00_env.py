from dotenv import load_dotenv
import os

# .env 파일 로드
load_dotenv()

# 환경 변수 읽기
api_key = os.getenv("API_KEY")
db_user = os.getenv("DB_USER")

print(api_key, db_user)
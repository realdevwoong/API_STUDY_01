from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()


client = OpenAI()
vector_store = client.vector_stores.create(        # Create vector store
    name="thesis analysis",
)
print(vector_store.id)

# 2. 먼저 파일을 일반 목적으로 업로드
# 'assistants'는 현재 유효한 purpose 값 중 하나입니다
file_object = client.files.create(
    file=open("transformer.pdf", "rb"),
    purpose="assistants"  # 'vector_store_file' 대신 'assistants' 사용
)
print(f"File ID: {file_object.id}")

# 3. 업로드된 파일을 벡터 스토어에 추가
file_batch = client.vector_stores.file_batches.create(
    vector_store_id=vector_store.id,
    file_ids=[file_object.id]
)
print(f"File Batch ID: {file_batch.id}")
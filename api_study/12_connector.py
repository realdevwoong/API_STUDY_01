from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()


resp = client.responses.create(
    model="gpt-5",
    tools=[
        {
            "type": "mcp",
            "server_label": "GoogleDrive",   # 서버 이름/라벨
            "connector_id": "connector_googledrive",  # Google Drive Connector ID
            "authorization": "<oauth access token>", # OAuth 토큰
            "require_approval": "never",     # 자동 허용
        },
    ],
    input="List my Google Drive files.",
)

print(resp.output_text)

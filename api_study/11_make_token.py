from google_auth_oauthlib.flow import Flow
import json

CLIENT_SECRET_FILE = 'client_secret_4.json'
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
REDIRECT_URI = 'http://localhost:3000/callback'

# 인증 플로우 생성
flow = Flow.from_client_secrets_file(
    CLIENT_SECRET_FILE,
    scopes=SCOPES,
    redirect_uri=REDIRECT_URI
)

# 인증 URL 생성
auth_url, _ = flow.authorization_url(
    access_type='offline',
    include_granted_scopes='true',
    prompt='consent'
)

print("\n\n")
print("===== 아래 URL을 복사하여 Windows 브라우저에 붙여넣으세요 =====")
print(auth_url)
print("========================================================\n")

# 사용자에게 인증 코드 입력 요청
auth_code = input("브라우저에서 인증 후 받은 코드를 입력하세요: ")

# 토큰 요청
flow.fetch_token(code=auth_code)
credentials = flow.credentials

print("\n===== 인증 성공 =====")
print(f"Access Token: {credentials.token}")
print(f"Refresh Token: {credentials.refresh_token}")
print(f"Expires at: {credentials.expiry}")
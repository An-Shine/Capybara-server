# FastAPI는 파이썬에서 API 서버를 빠르게 만들어주는 프레임워크
import csv
import os
import secrets

from fastapi import FastAPI, Depends, HTTPException
from fastapi.openapi.utils import status_code_ranges
from fastapi.security import HTTPBearer
from pydantic_settings import BaseSettings, SettingsConfigDict
from starlette.responses import FileResponse
from pydantic import BaseModel
from supabase_auth.errors import AuthApiError

# 서버 하나를 대표하는 앱 객체

# 플레이어 데이터
player = {}
app = FastAPI()

# HTTP(S) Request 에서 헤더에있는 "Bearer"를 의미
bearer_scheme = HTTPBearer(auto_error=False)

# .env 파일 읽어오기
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    supabase_url: str
    supabase_publishable_key: str

settings = Settings()
print(settings.supabase_url)
print(settings.supabase_publishable_key)

from supabase import create_client

# 수파베이스 연결
def make_supabase_client():
    return create_client(
        settings.supabase_url,
        settings.supabase_publishable_key,
    )

# 토큰으로 누가 보낸 요청인지 알아낸다
def get_current_user(credentials=Depends(bearer_scheme)):
    # 요청 헤더에 토큰이 없거나 우리가준 토큰이 아니면 401 에러

    if credentials is None:
        raise HTTPException(status_code = 401, detail="로그인이 필요합니다")
    # 수파베이스 연결
    client = make_supabase_client()

    try:
        result = client.auth.get_user(credentials.credentials)
    except AuthApiError as error:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")

    return {"user_id": result.user.id, "email": result.user.email}

@app.get("/player")
def get_player(user=Depends(get_current_user)):
    # 수파베이스 연결
    client = make_supabase_client()

    result = (client.table("player_data")
    .select("data")
    .eq("user_id", user["user_id"])
    .execute())

    if not result.data:
        return {}

    return result.data[0]["data"]

@app.get("/")
def root():
    return "카피바라 서버 출동 준비 완료!"


@app.post("/player")
def save_player(player_data: dict, user=Depends(get_current_user)):
    # 수파베이스 연결
    client = make_supabase_client()

    # update와의 차이점 : 넘겨주지 않은 데이터는 null이 아니라 기존것을 쓴다
    client.table("player_data").upsert({
        "user_id": user["user_id"],
        "data": player_data
    },
        on_conflict="user_id",
    ).execute()

    return player_data

# 회원가입 또는 로그인 요청 POST 데이터
class AccountRequest(BaseModel):
    email: str
    password: str

# Get /auth/register?email=capy@dev.com&password=1234qwer! 이런식으로
@app.post("/auth/register")
def register(body: AccountRequest):
    # 수파베이스 연결
    client = make_supabase_client()

    try:
        result = client.auth.sign_up({
            "email": body.email,
            "password": body.password,
        })
    except AuthApiError as error:
        # 중복된 계정이면 에러코드400, 이유 반환
        if error.code == "user_already_exists":
            raise HTTPException(status_code=400, detail="이미 가입한 이메일입니다")

    return {"email": body.email, "access_token": result.session.access_token}

@app.post("/auth/login")
def login(body: AccountRequest):
    # 수파베이스 연결
    client = make_supabase_client()

    try:
        result = client.auth.sign_in_with_password({
            "email": body.email,
            "password": body.password,
        })
    except AuthApiError as error:
        # 중복된 계정이면 에러코드400, 이유 반환
            raise HTTPException(status_code=401, detail="이메일 또는 비밀번호가 올바르지 않습니다.")

    return {"email": body.email, "access_token": result.session.access_token}

@app.get("/tables/attendance_reward")
def attendance_reward():
    # 수파베이스 연결
    client = make_supabase_client()

    result = (
        client.table("attendance_rewards")
        .select('day, type, amount')
        .order('day')
        .execute()
    )

    return result.data

@app.get("/tables/upgrade_specs")
def upgrade_specs():
    client = make_supabase_client()
    result = (
        client.table("upgrade_specs")
        .select('type, name, description_format, cost_currency_type, base_cost, cost_growth_rate, effect_per_level, max_level')
        .execute()
    )
    return result.data

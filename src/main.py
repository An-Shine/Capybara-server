# FastAPI는 파이썬에서 API 서버를 빠르게 만들어주는 프레임워크
import csv
import os

from fastapi import FastAPI
from starlette.responses import FileResponse
from fastapi import HTTPException
from pydantic import BaseModel

# 계정들 : {이메일 : 비밀번호}
accounts = {}

# 서버 하나를 대표하는 앱 객체

# 플레이어 데이터
player = {}
app = FastAPI()

@app.get("/player")
def get_player():
    return player

@app.post("/player")
def save_player (player_data : dict):
    player.clear()
    player.update(player_data)
    return player

# 회원가입 또는 로그인 요청 POST 데이터
class AccountRequest(BaseModel):
    email: str
    password: str

# Get /auth/register?email=capy@dev.com&password=1234qwer! 이런식으로
@app.post("/auth/register")
def register(body: AccountRequest):
    # 중복된 계정이면 에러코드400, 이유 반환
    if body.email in accounts:
        raise HTTPException(status_code=400, detail="이미 가입한 이메일입니다")
    accounts[body.email] = body.password
    return {"result": True}

@app.post("/auth/login")
def login(body: AccountRequest):
    # 없거나 틀린 계정은 401로 반환한다
    if accounts.get(body.email) != body.password:
        raise HTTPException(status_code=401, detail="이메일 또는 비밀번호가 올바르지 않습니다.")
    return {"email": body.email}

@app.get("/tables/attendance_reward")
def attendance_reward():
    rewards = []
    with open('Tables/AttendanceRewardTable.csv') as file:
        for row in csv.DictReader(file):
            rewards.append({
                "day": int(row["day"]),
                "type": row["type"],
                "amount": int(row["amount"]),
            })
    return rewards

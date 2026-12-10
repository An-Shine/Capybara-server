# FastAPI는 파이썬에서 API 서버를 빠르게 만들어주는 프레임워크
import os

from fastapi import FastAPI, HTTPException
from starlette.responses import FileResponse

# 서버 하나를 대표하는 앱 객체
app = FastAPI()

@app.get("/")
def root():
    return "이것은 카피바라 서버입니다"

@app.get("/hello")
def hello():
    return {'message': '졸려요잉'}

@app.get("/image/Aemeath")
def aemeath():
    return FileResponse('Images/Aemeath.png')

@app.get("/image/{name}")
def image(name: str):
    if os.path.exists(f"Images/{name}.png"):
        return FileResponse(f'Images/{name}.png')
    else:
        raise HTTPException(status_code=404, detail="그런 이미지는 없습니다.")

@app.get("/tables/attendance_reward")
def attendance_reward():
    return FileResponse('Tables/AttendanceRewardTable.csv')

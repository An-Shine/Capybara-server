# Capybara-server

## 실행

프로젝트 루트(`Capybara-server/`)에서 실행한다.

```
uv run uvicorn src.main:app --reload --port 8000
```

`src` 폴더 안에서 `uvicorn main:app`으로 켜면 `Tables/` 상대 경로를 찾지 못해 `/tables/attendance_reward`가 500을 돌려준다.

from fastapi import FastAPI

from routers import repairs  # routers 폴더의 repairs.py를 가져옴

app = FastAPI()  # 서버 본체. check.py가 app이라는 이름을 찾음

# repairs.py의 router에 모아 둔 주소들을 앱에 연결
app.include_router(repairs.router)


@app.get("/")
def root():
    return {"message": "수리점 API예요"}

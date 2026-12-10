"""FastAPI 依赖注入：用 Depends 把公共参数抽成一个可复用的依赖。

运行：
    uvicorn fastapi_demo.dependency_injection:app --reload
访问：
    http://127.0.0.1:8000/news/news_list?skip=0&limit=25
    http://127.0.0.1:8000/user/user_list?skip=10&limit=5
"""

from fastapi import Depends, FastAPI, Query

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


async def common_parameters(
    skip: int = Query(0, ge=0),
    # 原来是 le=60 但没有下界，传 limit=-5 也会放行
    limit: int = Query(10, ge=1, le=60),
):
    return {"skip": skip, "limit": limit}


@app.get("/news/news_list")
async def get_news_list(params=Depends(common_parameters)):
    return params


@app.get("/user/user_list")
async def get_user_list(params=Depends(common_parameters)):
    return params

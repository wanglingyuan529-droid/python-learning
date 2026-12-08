"""FastAPI 查询参数：用 Query 设置默认值、约束范围和接口描述。

运行：
    uvicorn fastapi_demo.query_params:app --reload
访问：
    http://127.0.0.1:8000/news/news_list?skip=0&limit=10
    http://127.0.0.1:8000/book?book=Python开发实战&money=88
"""

from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/news/news_list")
async def get_news_list(
    skip: int = Query(0, ge=0, lt=100, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="返回的记录数"),
):
    # 原来 skip 只写了 lt=100，没约束下界，传 -5 也放行
    return {"skip": skip, "limit": limit}


@app.get("/book")
async def get_book(
    book: str = Query("Python开发", min_length=5, max_length=255, description="书名"),
    money: int = Query(..., gt=50, lt=100, description="价格，必须落在 50~100 之间"),
):
    # 原代码两个问题：参数名 moeny 拼错（money），返回键名写成了 skip/limit 与参数不符
    return {"book": book, "money": money}

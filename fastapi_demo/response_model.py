"""FastAPI 响应模型：用 response_model 约束并过滤返回字段。

运行：
    uvicorn fastapi_demo.response_model:app --reload
访问：
    http://127.0.0.1:8000/news/1
"""

from fastapi import FastAPI
from pydantic import BaseModel


class News(BaseModel):
    id: int
    title: str
    content: str


app = FastAPI()


@app.get("/news/{news_id}", response_model=News)
async def get_news(news_id: int):
    # response_model 的作用：把返回值按 News 校验 + 过滤，
    # 多出来的字段不会出现在响应里，缺字段会直接报错
    return {
        "id": news_id,
        "title": f"这是第{news_id}本书",
        "content": "This is a good book",
    }

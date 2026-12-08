"""FastAPI 请求体参数：用 Pydantic 的 BaseModel + Field 校验 JSON 内容。

运行：
    uvicorn fastapi_demo.body_params:app --reload
访问：
    POST http://127.0.0.1:8000/book
    POST http://127.0.0.1:8000/register
    http://127.0.0.1:8000/docs    （在网页上直接试）
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Book(BaseModel):
    """图书信息。Field(...) 表示必填，Field(default=...) 表示可选。"""

    bookname: str = Field(..., min_length=2, max_length=20)
    author: str = Field(..., min_length=2, max_length=10)
    publisher: str = Field(default="黑马出版社")
    price: int = Field(..., gt=0)


class User(BaseModel):
    """注册用户。"""

    username: str = Field(default="张三", min_length=2, max_length=10)
    password: str = Field(..., min_length=3, max_length=10)


@app.post("/book")
async def add_book(book: Book):
    # 原代码返回键名是 "msg:"，多了一个冒号，前端拿字段时会踩空
    return {"msg": "添加图书成功", "data": book}


@app.post("/register")
async def register(user: User):
    return user

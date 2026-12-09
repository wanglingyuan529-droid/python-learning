"""FastAPI 响应类型：用 response_class 返回 HTML 而不是 JSON。

运行：
    uvicorn fastapi_demo.html_response:app --reload
访问：
    http://127.0.0.1:8000/html
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/html", response_class=HTMLResponse)
async def get_html():
    # 默认响应类型是 JSON，字符串会被包成 JSON 字符串；
    # 声明 response_class=HTMLResponse 后浏览器才会按 HTML 渲染
    return "<h1>这是一级标题</h1>"

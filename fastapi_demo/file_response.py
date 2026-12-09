"""FastAPI 响应类型：用 FileResponse 直接把磁盘文件发出去。

运行：
    uvicorn fastapi_demo.file_response:app --reload
访问：
    http://127.0.0.1:8000/file
"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

# 用 __file__ 定位，不要写 "./cat.png"：
# uvicorn 的工作目录不一定是 fastapi_demo/，写相对路径换个启动位置就 404
IMAGE_PATH = Path(__file__).parent / "cat.png"


@app.get("/file")
async def get_file():
    # FileResponse 会根据后缀自动设置 Content-Type，并支持断点续传（Range）
    return FileResponse(IMAGE_PATH)

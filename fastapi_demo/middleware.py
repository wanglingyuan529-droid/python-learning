"""FastAPI 中间件：用 @app.middleware("http") 在请求前后插入逻辑。

运行：
    uvicorn fastapi_demo.middleware:app --reload
访问：
    http://127.0.0.1:8000/anything
观察终端输出（后注册的中间件在外层，所以 2 先开始、后结束）：
    中间件2开始了 -> 中间件1开始了 -> 中间件1结束了 -> 中间件2结束了
"""

from fastapi import FastAPI

app = FastAPI()


@app.middleware("http")
async def middleware1(request, call_next):
    print("中间件1开始了")
    response = await call_next(request)
    print("中间件1结束了")
    return response


@app.middleware("http")
async def middleware2(request, call_next):
    # 原代码这里也叫 middleware1，第二个定义直接遮蔽了第一个，
    # 调试时无法分辨日志是谁打的，名字必须唯一
    print("中间件2开始了")
    response = await call_next(request)
    print("中间件2结束了")
    return response

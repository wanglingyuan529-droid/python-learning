"""FastAPI 异常处理：用 HTTPException 返回指定状态码和错误信息。

运行：
    uvicorn fastapi_demo.exception_handling:app --reload
访问：
    http://127.0.0.1:8000/news/3    正常返回
    http://127.0.0.1:8000/news/9    返回 404
"""

from fastapi import FastAPI, HTTPException

app = FastAPI()

# 用 set 而不是 list：查找是 O(1)，语义上也更像「一组合法 ID」
NEWS_IDS = {1, 2, 3, 4, 5, 6}


@app.get("/news/{news_id}")
async def get_news(news_id: int):
    # 参数名不用 id：会遮蔽内置函数 id()
    if news_id not in NEWS_IDS:
        raise HTTPException(status_code=404, detail="您查找的接口不存在")
    return {"id": news_id}

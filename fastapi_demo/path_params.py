"""FastAPI 路径参数：用 Path 做类型标注之外的额外约束。

运行：
    uvicorn fastapi_demo.path_params:app --reload
访问：
    http://127.0.0.1:8000/news/id/50
    http://127.0.0.1:8000/news/name/科技
    http://127.0.0.1:8000/docs    （自动生成的交互文档）
"""

from fastapi import FastAPI, Path

app = FastAPI()


@app.get("/news/id/{news_id}")
async def get_news_by_id(
    news_id: int = Path(..., ge=1, le=100, description="新闻分类 ID，1~100")
):
    # 参数名不用 id：内置函数 id() 会被遮蔽，读起来也更容易混淆
    # ge/le 是闭区间，比原来的 gt=0/lt=101 更能表达「1 到 100」
    return {"分类": "按 ID", "ID": news_id}


@app.get("/news/name/{name}")
async def get_news_by_name(
    name: str = Path(..., min_length=2, max_length=10, description="新闻分类名")
):
    # 原代码 return {"名称是：": {name}} 里的 {name} 是 set 而不是字符串，
    # 序列化出来会变成 ["科技"]，正确写法是直接返回 name
    return {"分类": "按名称", "名称": name}

# python-learning

Python 学习练习仓库，按主题分目录，每个文件是一个可独立运行的示例。

## 目录结构

```
python-learning/
├── basics/                 基础语法
│   └── circle.py           圆周长与面积（函数化 + main 入口）
├── fastapi_demo/           FastAPI Web 框架
│   ├── path_params.py      路径参数 + Path 约束
│   ├── query_params.py     查询参数 + Query 默认值与校验
│   └── body_params.py      请求体参数 + Pydantic 模型校验
├── requirements.txt
└── .gitignore
```

## 环境准备

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 运行

基础练习直接当模块跑，避免依赖当前工作目录：

```bash
python -m basics.circle
```

FastAPI 示例各自带一个独立的 `app`，挑一个启动：

```bash
uvicorn fastapi_demo.path_params:app --reload
```

启动后打开 <http://127.0.0.1:8000/docs> 可以在网页上直接调接口，
三个模块的路由互不重叠，也可以换成 `query_params` 或 `body_params`。

## 命名约定

- 模块名：全小写 + 下划线，不用中文、不加日期后缀（时间交给 git 记录）
- 类名：PascalCase
- 函数、变量：snake_case
- 每个文件顶部写一句 docstring 说明它演示什么、怎么运行

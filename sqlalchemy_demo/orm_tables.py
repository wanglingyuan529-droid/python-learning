"""SQLAlchemy 2.x 异步 ORM 建表示例。

运行（需要本机 MySQL，并预先建好 sb_study 库）：
    python -m sqlalchemy_demo.orm_tables

连接串默认连本地 sb_study，可用环境变量覆盖：
    DATABASE_URL="mysql+aiomysql://user:pass@host:3306/db?charset=utf8mb4"
"""

import asyncio
import os
from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# 密码不写死在代码里，用环境变量覆盖；默认值只是本机学习环境
ASYNC_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+aiomysql://root:123456@localhost:3306/sb_study?charset=utf8mb4",
)

# echo=True 会把每条 SQL 打到控制台，学习阶段有用，生产要关
async_engine = create_async_engine(ASYNC_DATABASE_URL, echo=True)


class Base(DeclarativeBase):
    """所有模型共用的基类。

    DeclarativeBase 的子类只要不定义 __tablename__ 就是抽象基类，
    在这里定义的列会被每个具体模型继承，相当于一个 mixin。
    """

    # 用 server_default 让 MySQL 在 DDL 里生成 DEFAULT CURRENT_TIMESTAMP，
    # 这样 ORM 之外的普通 INSERT 不传时间也不会因 NOT NULL 失败。
    # 若写成 insert_default，默认值只存在于客户端，表结构里没有默认值。
    create_time: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), comment="创建时间"
    )
    # update_time 额外挂 onupdate，由 ORM 在 UPDATE 时改写；MySQL 侧靠触发器才有同等行为
    update_time: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        comment="更新时间",
    )


class User(Base):
    # 表名用复数：原写法 user1 的 1 是无意义后缀，
    # 而 user 本身是 MySQL 的保留表名，用复数可以规避
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, comment="用户id")
    username: Mapped[str] = mapped_column(String(50), unique=True, comment="用户名")
    password: Mapped[str] = mapped_column(String(255), comment="密码")


async def create_tables() -> None:
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def main() -> None:
    await create_tables()
    # 不 dispose 连接池，asyncio.run 结束时可能残留连接并报警告
    await async_engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())

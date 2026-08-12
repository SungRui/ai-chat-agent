"""
这是python的多行字符串
叫：docstring（文档字符串）
作用：给人看的。
不会执行
"""

# 从fastapi导入FastAPI
# FastAPI 是一个 Python Web框架
# 作用：让Python函数变成接口
from fastapi import FastAPI


@app.get("/")  # 这是路由，意思是访问 GET / 执行root函数
def root():  # def：定义函数
    return {"message": "AI Agent Backend Running"}


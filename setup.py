"""
cx_Freeze 打包配置
===============
使用方式:
  pip install cx_Freeze
  python setup.py build
"""

from cx_Freeze import setup, Executable

setup(
    name="todo",
    version="1.0.1",
    description="vibe-coding todolist — 命令行待办事项管理工具",
    author="Human Reviewer",
    executables=[
        Executable(
            "todo.py",
            target_name="todo",
        )
    ],
    options={
        "build_exe": {
            "includes": ["json", "os", "sys", "uuid", "datetime"],
            "include_msvcr": True,
        }
    },
)

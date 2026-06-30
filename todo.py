#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vibe-coding todolist — 命令行待办事项管理工具
==============================================
使用 Python 标准库开发，数据存储在本地 JSON 文件中。
支持增删改查、优先级管理、完成标记等核心功能。

用法: python todo.py <命令> [选项]
"""

import json
import os
import sys
import uuid
from datetime import datetime

# ============================================================
# Windows 控制台 UTF-8 编码适配
# ============================================================
if sys.platform == "win32":
    # 尝试将 stdout 包装为支持 UTF-8（处理 Emoji 字符）
    import io
    sys.stdout = io.TextIOWrapper(
        sys.stdout.buffer,
        encoding="utf-8",
        errors="replace",
    )

# ============================================================
# 配置常量
# ============================================================
VERSION = "1.0.1"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "data")
DATA_FILE = os.path.join(DATA_DIR, "todos.json")
VALID_PRIORITIES = ("high", "normal", "low")

# ============================================================
# 终端颜色 (ANSI)
# 在 Windows cmd 中可能不显示，使用文本标记作为降级方案
# ============================================================
_COLORS = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "cyan": "\033[96m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "reset": "\033[0m",
}


def _color(text: str, color: str) -> str:
    """包裹 ANSI 颜色，如果环境不支持会原样返回"""
    return f"{_COLORS.get(color, '')}{text}{_COLORS['reset']}"


# ============================================================
# 数据层：JSON 文件读写
# ============================================================
def _ensure_data_dir():
    """确保数据目录存在"""
    os.makedirs(DATA_DIR, exist_ok=True)


def load_todos() -> list[dict]:
    """
    从 JSON 文件加载待办列表。
    文件不存在或格式错误时返回空列表。
    """
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_todos(todos: list[dict]):
    """将待办列表保存到 JSON 文件"""
    _ensure_data_dir()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


# ============================================================
# 辅助函数
# ============================================================
def _generate_id() -> str:
    """生成唯一的待办 ID（8位短UUID）"""
    return uuid.uuid4().hex[:8]


def _format_time(iso_str: str) -> str:
    """将 ISO 时间字符串格式化为更友好的显示"""
    try:
        dt = datetime.fromisoformat(iso_str)
        return dt.strftime("%Y-%m-%d %H:%M")
    except (ValueError, TypeError):
        return iso_str


def _find_by_id(todos: list[dict], partial_id: str) -> dict | None:
    """
    通过 ID 前缀匹配查找待办。
    如果找到多个匹配项，返回完全匹配的那一个（若存在），否则返回第一个匹配。
    """
    partial_id = partial_id.strip()
    matches = [t for t in todos if t["id"].startswith(partial_id)]
    if not matches:
        return None
    # 尝试精确匹配
    exact = [t for t in matches if t["id"] == partial_id]
    if exact:
        return exact[0]
    return matches[0]


def _priority_label(priority: str) -> str:
    """返回优先级的中文标签（带颜色）"""
    labels = {
        "high": _color("⚠ 高", "red"),
        "normal": _color("● 中", "yellow"),
        "low": _color("↓ 低", "dim"),
    }
    return labels.get(priority, priority)


def _done_mark(done: bool) -> str:
    """返回完成状态的文本标记"""
    if done:
        return _color("[✓ 已完成]", "green")
    return _color("[  未完成]", "dim")


# ============================================================
# 命令处理函数
# ============================================================
def cmd_add(args: list[str]):
    """添加新的待办事项"""
    content = None
    priority = "normal"

    # 解析参数
    i = 0
    while i < len(args):
        if args[i] in ("-p", "--priority"):
            if i + 1 < len(args):
                priority = args[i + 1]
                i += 2
            else:
                print("错误：-p 参数需要指定优先级 (high/normal/low)")
                return
        elif not args[i].startswith("-") and content is None:
            content = args[i]
            i += 1
        else:
            i += 1

    if not content:
        print("错误：请指定待办内容")
        print("用法: python todo.py add <内容> [-p 优先级]")
        return

    if priority not in VALID_PRIORITIES:
        print(f"错误：无效的优先级 '{priority}'，可选: high/normal/low")
        return

    todos = load_todos()
    new_todo = {
        "id": _generate_id(),
        "content": content,
        "priority": priority,
        "done": False,
        "created_at": datetime.now().isoformat(),
    }
    todos.append(new_todo)
    save_todos(todos)

    print(f"✓ 已添加待办 [{new_todo['id']}] {_priority_label(priority)} {content}")


def cmd_list(args: list[str]):
    """列出待办事项，支持筛选"""
    todos = load_todos()
    if not todos:
        print("待办列表为空。使用 'python todo.py add <内容>' 添加第一条待办。")
        return

    # 解析筛选参数
    filter_mode = "all"  # all / done / undone
    for arg in args:
        if arg == "--done":
            filter_mode = "done"
        elif arg == "--undone":
            filter_mode = "undone"
        elif arg == "--all":
            filter_mode = "all"

    # 筛选
    if filter_mode == "done":
        todos = [t for t in todos if t["done"]]
    elif filter_mode == "undone":
        todos = [t for t in todos if not t["done"]]

    if not todos:
        label_map = {"done": "已完成", "undone": "未完成", "all": ""}
        print(f"没有{label_map.get(filter_mode, '')}的待办事项。")
        return

    # 排序：未完成在前，优先级高在前
    priority_order = {"high": 0, "normal": 1, "low": 2}
    todos_sorted = sorted(
        todos,
        key=lambda t: (t["done"], priority_order.get(t["priority"], 1), t["created_at"]),
        reverse=False,
    )

    # 输出
    print(f"\n{'='*64}")
    print(f"  📋 待办列表 (共 {len(todos_sorted)} 项)")
    print(f"{'='*64}")
    for todo in todos_sorted:
        id_short = todo["id"]
        done = _done_mark(todo["done"])
        priority = _priority_label(todo["priority"])
        content = todo["content"]
        time_str = _format_time(todo["created_at"])
        # 已完成项用删除线效果（显示标记）
        if todo["done"]:
            content = _color(content, "dim")

        print(f"  [{id_short}] {done} {priority}")
        print(f"         {content}")
        print(f"         {_color(time_str, 'dim')}")
        print()
    print(f"{'='*64}\n")


def cmd_update(args: list[str]):
    """修改待办事项"""
    target_id = None
    new_content = None
    new_priority = None
    set_done = None  # True/False/None

    i = 0
    while i < len(args):
        if args[i] in ("-c", "--content"):
            if i + 1 < len(args):
                new_content = args[i + 1]
                i += 2
            else:
                print("错误：-c 参数需要指定内容")
                return
        elif args[i] in ("-p", "--priority"):
            if i + 1 < len(args):
                new_priority = args[i + 1]
                i += 2
            else:
                print("错误：-p 参数需要指定优先级")
                return
        elif args[i] == "--done":
            set_done = True
            i += 1
        elif args[i] == "--undone":
            set_done = False
            i += 1
        elif not args[i].startswith("-") and target_id is None:
            target_id = args[i]
            i += 1
        else:
            i += 1

    if target_id is None:
        print("错误：请指定要修改的待办 ID")
        print("用法: python todo.py update <ID> [-c 内容] [-p 优先级] [--done|--undone]")
        return

    if new_priority and new_priority not in VALID_PRIORITIES:
        print(f"错误：无效的优先级 '{new_priority}'，可选: high/normal/low")
        return

    if new_content is None and new_priority is None and set_done is None:
        print("错误：请至少指定一项要修改的内容 (-c/-p/--done/--undone)")
        return

    todos = load_todos()
    todo = _find_by_id(todos, target_id)
    if not todo:
        print(f"错误：找不到 ID 为 '{target_id}' 的待办事项")
        # 提示可用ID
        if todos:
            ids = [t["id"] for t in todos]
            print(f"当前可用的 ID: {', '.join(ids)}")
        return

    if new_content is not None:
        todo["content"] = new_content
    if new_priority is not None:
        todo["priority"] = new_priority
    if set_done is not None:
        todo["done"] = set_done

    save_todos(todos)
    print(f"✓ 已更新待办 [{todo['id']}]")
    print(f"  {_done_mark(todo['done'])} {_priority_label(todo['priority'])} {todo['content']}")


def cmd_done(args: list[str]):
    """标记待办为已完成"""
    if not args:
        print("错误：请指定要完成的待办 ID")
        print("用法: python todo.py done <ID>")
        return

    target_id = args[0]
    todos = load_todos()
    todo = _find_by_id(todos, target_id)
    if not todo:
        print(f"错误：找不到 ID 为 '{target_id}' 的待办事项")
        _show_available_ids(todos)
        return

    if todo["done"]:
        print(f"待办 [{todo['id']}] 已经是已完成状态了。")
        return

    todo["done"] = True
    save_todos(todos)
    print(f"✓ 已标记为完成 [{todo['id']}] {todo['content']}")


def cmd_undone(args: list[str]):
    """标记待办为未完成"""
    if not args:
        print("错误：请指定要取消完成的待办 ID")
        print("用法: python todo.py undone <ID>")
        return

    target_id = args[0]
    todos = load_todos()
    todo = _find_by_id(todos, target_id)
    if not todo:
        print(f"错误：找不到 ID 为 '{target_id}' 的待办事项")
        _show_available_ids(todos)
        return

    if not todo["done"]:
        print(f"待办 [{todo['id']}] 本来就是未完成状态。")
        return

    todo["done"] = False
    save_todos(todos)
    print(f"✓ 已取消完成标记 [{todo['id']}] {todo['content']}")


def cmd_delete(args: list[str]):
    """删除待办事项"""
    if not args:
        print("错误：请指定要删除的待办 ID")
        print("用法: python todo.py delete <ID>")
        return

    target_id = args[0]
    todos = load_todos()
    todo = _find_by_id(todos, target_id)
    if not todo:
        print(f"错误：找不到 ID 为 '{target_id}' 的待办事项")
        _show_available_ids(todos)
        return

    # 确认删除
    print(f"确定要删除以下待办吗？")
    print(f"  [{todo['id']}] {_done_mark(todo['done'])} {todo['content']}")
    confirm = input("确认删除 (y/N): ").strip().lower()
    if confirm not in ("y", "yes"):
        print("已取消删除。")
        return

    todos = [t for t in todos if t["id"] != todo["id"]]
    save_todos(todos)
    print(f"✓ 已删除待办 [{todo['id']}]")


def cmd_help(_args: list[str] | None = None):
    """显示帮助信息"""
    help_text = f"""
╔══════════════════════════════════════════════════════════════╗
║           vibe-coding todolist  v{VERSION}                       ║
║           命令行待办事项管理工具                                  ║
╚══════════════════════════════════════════════════════════════╝

  📌 命令列表

    {_color('add', 'bold')}    <内容> [-p 优先级]    添加新的待办事项
              -p high | normal | low  (默认: normal)

    {_color('list', 'bold')}   [--all|--done|--undone]   列出待办事项
              --all    显示所有待办 (默认)
              --done   仅显示已完成的
              --undone 仅显示未完成的

    {_color('update', 'bold')} <ID> [-c 内容] [-p 优先级] [--done|--undone]
              修改待办事项

    {_color('done', 'bold')}   <ID>                标记待办为已完成

    {_color('undone', 'bold')} <ID>                取消待办的完成标记

    {_color('delete', 'bold')} <ID>                删除待办事项

    {_color('help', 'bold')}                       显示此帮助信息

    {_color('version', 'bold')}                    显示版本信息

  🔹 优先级说明

    {_priority_label('high')}   - 紧急重要，优先处理
    {_priority_label('normal')} - 一般事项
    {_priority_label('low')}    - 不紧急，可延后处理

  💡 使用技巧

    • ID 支持前缀匹配：只需输入 ID 的前几位即可
    • 数据自动保存到 data/todos.json 文件
    • Ctrl+C 可随时中断程序

  📂 数据位置

    数据文件: {DATA_FILE}

"""
    print(help_text)


def cmd_version(_args: list[str] | None = None):
    """显示版本信息"""
    print(f"vibe-coding todolist v{VERSION}")
    print(f"Python {sys.version}")
    print(f"数据目录: {DATA_DIR}")


def _show_available_ids(todos: list[dict]):
    """显示可用的待办 ID 列表"""
    if todos:
        ids = [t["id"] for t in todos]
        print(f"当前可用的 ID: {', '.join(ids)}")


# ============================================================
# 命令路由表
# ============================================================
COMMANDS = {
    "add": cmd_add,
    "list": cmd_list,
    "update": cmd_update,
    "done": cmd_done,
    "undone": cmd_undone,
    "delete": cmd_delete,
    "help": cmd_help,
    "version": cmd_version,
}


# ============================================================
# 程序入口
# ============================================================
def main():
    if len(sys.argv) < 2:
        print("vibe-coding todolist — 命令行待办事项工具")
        print("输入 'python todo.py help' 查看使用说明。")
        return

    command = sys.argv[1].lower()
    args = sys.argv[2:]

    if command in COMMANDS:
        COMMANDS[command](args)
    else:
        print(f"错误：未知命令 '{command}'")
        print("可用命令: " + ", ".join(COMMANDS.keys()))
        print("输入 'python todo.py help' 查看详细帮助。")


if __name__ == "__main__":
    main()

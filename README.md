# vibe-coding todolist

> 一个使用 Python 标准库开发的命令行待办事项管理工具。
> 支持增删改查、优先级管理、完成标记，数据存储在本地 JSON 文件中。
>
> 本项目是 **vibe-coding（氛围编程）** 实战作业 —— 借助 AI 编程工具，以自然语言描述需求，在理解代码的基础上进行审查、调试和迭代优化。

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.0.1-orange.svg)]()

---

## 📋 目录

- [功能特性](#-功能特性)
- [系统要求](#-系统要求)
- [快速开始](#-快速开始)
- [命令参考](#-命令参考)
- [项目结构](#-项目结构)
- [数据存储](#-数据存储)
- [打包部署](#-打包部署)
- [审查与修改记录](#-审查与修改记录)
- [版本历史](#-版本历史)
- [许可证](#-许可证)

---

## ✨ 功能特性

- ✅ **添加 (add)** — 添加新的待办事项，支持设置优先级
- ✅ **删除 (delete)** — 删除待办事项（带确认提示）
- ✅ **修改 (update)** — 修改待办事项的内容、优先级或完成状态
- ✅ **查看 (list)** — 列出所有待办事项，支持按完成状态筛选
- ✅ **完成标记 (done/undone)** — 标记事项为已完成 / 取消完成标记
- ✅ **优先级管理** — 支持高 / 中 / 低三种优先级，终端彩色显示
- ✅ **数据持久化** — 使用 JSON 文件本地存储，程序退出数据不丢失
- ✅ **ID 前缀匹配** — 输入 ID 前几位即可操作，无需完整 ID
- ✅ **零依赖** — 仅使用 Python 标准库，无需安装第三方包

---

## 💻 系统要求

| 项目 | 要求 |
|------|------|
| Python | 3.6 或更高版本 |
| 操作系统 | Windows / macOS / Linux |
| 依赖 | 无（仅使用标准库） |

---

## 🚀 快速开始

### 1. 运行程序

```bash
# 查看帮助
python todo.py help

# 查看版本
python todo.py version
```

### 2. 添加待办事项

```bash
# 添加普通待办
python todo.py add "买早餐"

# 添加高优先级待办
python todo.py add "准备周会材料" -p high

# 添加低优先级待办
python todo.py add "整理文件" -p low
```

### 3. 查看待办事项

```bash
# 查看所有待办
python todo.py list

# 仅查看未完成的
python todo.py list --undone

# 仅查看已完成的
python todo.py list --done
```

### 4. 标记完成 / 取消完成

```bash
# 标记为已完成
python todo.py done <ID>

# 标记为未完成
python todo.py undone <ID>
```

### 5. 修改待办事项

```bash
# 修改内容
python todo.py update <ID> -c "新内容"

# 修改优先级
python todo.py update <ID> -p high

# 标记为已完成
python todo.py update <ID> --done

# 组合修改
python todo.py update <ID> -c "新标题" -p low --undone
```

### 6. 删除待办事项

```bash
python todo.py delete <ID>
```

---

## 📖 命令参考

### 全局命令

| 命令 | 说明 |
|------|------|
| `help` | 显示帮助信息 |
| `version` | 显示版本信息 |

### add — 添加待办

```
python todo.py add <内容> [-p 优先级]
```

| 参数 | 说明 |
|------|------|
| `<内容>` | 待办事项描述（必填） |
| `-p, --priority` | 优先级：`high` / `normal` / `low`（默认: `normal`） |

### list — 列出待办

```
python todo.py list [--all|--done|--undone]
```

| 参数 | 说明 |
|------|------|
| `--all` | 显示所有待办（默认） |
| `--done` | 仅显示已完成的 |
| `--undone` | 仅显示未完成的 |

### update — 修改待办

```
python todo.py update <ID> [-c 内容] [-p 优先级] [--done|--undone]
```

| 参数 | 说明 |
|------|------|
| `<ID>` | 待办 ID（支持前缀匹配） |
| `-c, --content` | 新的内容 |
| `-p, --priority` | 新的优先级 |
| `--done` | 标记为已完成 |
| `--undone` | 标记为未完成 |

### done / undone — 完成状态

```bash
python todo.py done <ID>      # 标记为已完成
python todo.py undone <ID>    # 标记为未完成
```

### delete — 删除待办

```bash
python todo.py delete <ID>    # 删除待办事项（需确认）
```

---

## 📁 项目结构

```
Todolist/
├── todo.py            # 主程序文件
├── README.md          # 项目说明文档
├── setup.py           # cx_Freeze 打包配置
└── data/              # 数据目录（自动创建）
    └── todos.json     # 待办数据文件（JSON 格式）
```

---

## 💾 数据存储

### JSON 数据结构

每个待办事项以如下结构存储在 `data/todos.json` 中：

```json
{
  "id": "a1b2c3d4",
  "content": "待办内容",
  "priority": "normal",
  "done": false,
  "created_at": "2026-06-30T16:30:00.123456"
}
```

### 字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| `id` | string | 8 位短 UUID，唯一标识 |
| `content` | string | 待办事项内容 |
| `priority` | string | 优先级：`high` / `normal` / `low` |
| `done` | boolean | 是否已完成 |
| `created_at` | string | 创建时间（ISO 8601 格式） |

### 关键实现细节

- 数据文件编码为 **UTF-8**，确保中文内容正确存储和读取
- 写入时设置 `ensure_ascii=False`，使 JSON 文件中的中文可读
- 文件不存在或格式错误时自动初始化为空列表，不会导致程序崩溃
- `data/` 目录首次写入时自动创建

---

## 📦 打包部署

### 方式一：PyInstaller（推荐）

```bash
# 1. 安装 PyInstaller
pip install pyinstaller

# 2. 打包为单个可执行文件
pyinstaller --onefile todo.py

# 3. 可执行文件位于 dist/todo.exe (Windows) 或 dist/todo (Linux/macOS)
```

### 方式二：cx_Freeze

```bash
# 1. 安装 cx_Freeze
pip install cx_Freeze

# 2. 使用 setup.py 打包
python setup.py build

# 3. 构建结果位于 build/ 目录
```

---

## 🔍 审查与修改记录

### v1.0.1 (Review Round 1)

> **审查人**：Human Reviewer  
> **审查日期**：2026-06-30  
> **审查范围**：代码质量、用户体验、跨平台兼容性

| # | 问题描述 | 严重程度 | 修复方式 |
|---|---------|---------|---------|
| 1 | `_ensure_data_dir()` 每次运行都打印"已创建数据目录"，干扰用户操作 | 🟡 中 | 移除 `print()` 语句，目录创建操作静默执行 |
| 2 | 使用 ANSI 转义码 `\033[9m` 实现删除线效果，Windows cmd.exe 不支持 | 🟡 中 | 改为使用 `[完成]` / `[未完成]` 文本标记，同时保留 ANSI 颜色以供支持终端使用（Windows Terminal、PowerShell 等） |
| 3 | 用户必须输入完整的 8 位 ID 才能操作，不够便捷 | 🟢 低 | 新增 `_find_by_id()` 方法，支持 ID 前缀匹配；输入前几位即可定位待办 |
| 4 | 列表输出不显示 ID，用户无法快速复制 ID 进行后续操作 | 🟢 低 | 列表每项标题行增加短 ID（8 位）展示，格式为 `[id]` |
| 5 | `delete` 命令没有确认步骤，容易误删 | 🟡 中 | 增加交互式确认提示 `确认删除 (y/N):`，防止误操作 |
| 6 | 命令参数解析不够健壮，`-p` 后缺值时会取到下一个参数当成优先级 | 🟡 中 | 完善参数解析逻辑，添加明确的边界检查和错误提示 |
| 7 | 未找到 ID 时只提示错误，不告诉用户有哪些有效 ID | 🟢 低 | 在"找不到 ID"的错误提示后，追加列出当前所有可用 ID |

### v1.0.0

- **初始版本**：完成基础 CRUD 功能、优先级管理、JSON 数据持久化、帮助系统

---

## 📜 版本历史

| 版本 | 日期 | 变更说明 |
|------|------|---------|
| **v1.0.1** | 2026-06-30 | 添加 ID 前缀匹配、删除确认机制、优化错误提示、改进跨平台兼容性 |
| **v1.0.0** | 2026-06-30 | 初始版本，支持增删改查、完成标记、优先级管理、JSON 持久化 |

---

## 📄 许可证

本项目采用 [MIT License](https://opensource.org/licenses/MIT) 开源。

---

## 🙏 致谢

本项目基于 DAY2 实验手册「作业三：vibe-coding todolist」指导完成。感谢 AI 编程工具在开发过程中的辅助，从需求分析、代码生成到审查优化的全流程协作。

> **Vibe-coding 心得**：好的 Prompt 是成功的一半 —— 先理清需求和数据结构，再分步骤向 AI 描述任务，逐步迭代远比一次性描述所有需求效果好。

---

*Made with ❤️ and vibe-coding*

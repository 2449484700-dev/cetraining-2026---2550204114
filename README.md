# 本地 clone 与修改

![Python](https://img.shields.io/badge/Python-3.6+-green.svg)

Python 基础编程训练项目，涵盖常用算法、数据结构与实用工具的实现。项目包含加法计算、括号匹配判断、学生信息管理、单词频率统计四个模块。

---

## 基本信息

| 项目 | 内容 |
|---|---|
| **课程名称** | 计算机工程训练 |
| **姓名** | 巨强 |
| **学号** | 2550204114 |
| **班级** | 计算机科学与技术 1 班 |
| **GitHub 用户名** | [2449484700-dev](https://github.com/2449484700-dev) |

---

## 项目文件

| 文件 | 说明 |
|---|---|
| `add.py` | 加法函数 — 简单的两数求和 |
| `bracket_match.py` | 括号匹配判断 — 栈（Stack）数据结构 |
| `student_management.py` | 学生信息管理系统 — 增删改查（CRUD）菜单 |
| `word_counter.py` | 单词频率统计 — 读取文本文件统计词频 |
| `sample.txt` | 单词统计的测试数据文件 |

---

## 1. add.py — 加法函数

最简单的函数，返回两数之和。

```python
def add(a, b):
    return a + b
```

**运行：**
```bash
python add.py
```

---

## 2. bracket_match.py — 括号匹配判断

使用**栈（Stack）**数据结构判断表达式中的括号是否匹配。支持三种括号：`()`、`[]`、`{}`。

### 算法原理

```
遇到 '(' → push     栈: ['(']
遇到 '[' → push     栈: ['(', '[']
遇到 ']' → pop      栈顶是 '[' → 匹配 ✓
遇到 ')' → pop      栈顶是 '(' → 匹配 ✓
                    栈为空 → 全部匹配 ✓
```

- **时间复杂度**：O(n)，每个字符只处理一次
- **空间复杂度**：O(n)，最坏情况全部为左括号入栈

### 核心函数

```python
def is_bracket_balanced(expression):
    """
    返回: (bool, str) — (是否匹配, 错误信息)
    """
```

**运行：**
```bash
python bracket_match.py
```

### 测试结果

| 输入 | 结果 | 说明 |
|---|---|---|
| `()` | OK | 基本匹配 |
| `()[]{}` | OK | 多类型顺序匹配 |
| `([{}])` | OK | 嵌套匹配 |
| `(]` | X | 类型不匹配 |
| `([)]` | X | 交叉不匹配 |
| `a+(b*[c-{d/e}])` | OK | 混合非括号字符 |

---

## 3. student_management.py — 学生信息管理系统

基于命令行的学生信息增删改查（CRUD）系统，数据以字典形式存储在列表中。

### 功能菜单

```
========================================
     学生信息管理系统
========================================
  1. 添加学生
  2. 删除学生
  3. 修改学生信息
  4. 查询学生
  5. 显示所有学生
  0. 退出系统
========================================
```

### 架构设计

- **数据容器**：`students = []`，每个学生为 `dict`
- **表驱动模式**：`menu_options` 字典将数字映射到函数引用，避免冗长的 `if-elif` 链
- **输入校验**：`safe_input()` 封装空值检查，禁止空学号
- **安全删除**：先查找再删除，避免遍历列表时修改列表

**运行：**
```bash
python student_management.py
```

---

## 4. word_counter.py — 单词频率统计

读取文本文件，统计每个单词出现的次数，按频率降序输出。

### 核心函数

```python
def count_words(filepath):
    """
    返回: dict — {单词: 出现次数}，按次数降序
    """
```

### 设计要点

- **逐行读取**：大文件不会撑爆内存
- **`Counter`**：高效的频率统计，内置 `most_common()` 降序排列
- **正则提取**：`[a-zA-Z0-9]+` 提取纯字母数字单词，忽略标点
- **忽略大小写**：`.lower()` 统一转小写，`Hello` 和 `hello` 算同一单词

**运行：**
```bash
python word_counter.py sample.txt
```

### 输出示例

```
单词                  次数
----------------------------
hello               5
python              4
world               3
is                  1
great               1
again               1

共 6 个不同单词。
```

---

## 环境要求

- **Python** 3.6+
- **Git** 2.54+（用于版本控制）

## 运行方式

```bash
# Clone 仓库
git clone https://github.com/2449484700-dev/cetraining-2026---2550204114.git
cd cetraining-2026---2550204114

# 运行任一程序
python bracket_match.py
python student_management.py
python word_counter.py sample.txt
python add.py
```
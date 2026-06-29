# -*- coding: utf-8 -*-
"""
括号匹配判断 —— 使用栈（Stack）数据结构。
支持三种括号：圆括号 ()、方括号 []、花括号 {}
"""


def is_bracket_balanced(expression):
    """
    判断表达式中的括号是否匹配。

    参数:
        expression: str —— 待检查的字符串

    返回:
        bool —— 括号全部匹配返回 True，否则返回 False
        str  —— 错误信息（匹配时为空字符串）

    算法：栈
    - 遇到左括号 → 压入栈顶
    - 遇到右括号 → 弹出栈顶，检查是否匹配
    - 遍历结束后，栈为空则说明全部匹配
    """
    # 定义三种括号的对应关系
    # 键 = 右括号（需要匹配的目标）
    # 值 = 对应的左括号
    pairs = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    # 所有左括号的集合，用于快速判断
    left_brackets = {"(", "[", "{"}

    # 栈 —— 用列表模拟，列表末尾为栈顶
    stack = []

    # 遍历字符串中的每个字符，同时记录位置（方便报错时定位）
    for i, char in enumerate(expression):
        if char in left_brackets:
            # 情况 1：遇到左括号 —— 压入栈
            stack.append(char)

        elif char in pairs:
            # 情况 2：遇到右括号 —— 需要匹配
            if not stack:
                # 栈为空，说明多了右括号
                return False, f"位置 {i}: 右括号 '{char}' 没有对应的左括号"

            top = stack.pop()  # 弹出栈顶左括号
            expected = pairs[char]  # 该右括号应该匹配的左括号
            if top != expected:
                return False, (
                    f"位置 {i}: 右括号 '{char}' 与栈顶 '{top}' 不匹配，"
                    f"期望 '{expected}'"
                )

        # 情况 3：非括号字符 —— 忽略

    # 遍历结束，检查栈是否为空
    if stack:
        # 栈中还有未闭合的左括号
        remaining = "".join(stack)
        return False, f"表达式结束后仍有未闭合的左括号: '{remaining}'"

    return True, ""


# ============================================================
# 测试用例
# ============================================================
if __name__ == "__main__":
    test_cases = [
        "()",                        # 简单匹配
        "()[]{}",                    # 多种括号正确匹配
        "([{}])",                    # 嵌套匹配
        "(]",                        # 类型不匹配
        "([)]",                      # 交叉 —— 不匹配
        "((()))",                    # 深层嵌套匹配
        "(",                         # 缺少右括号
        ")",                         # 缺少左括号
        "{[()]}",                    # 正确嵌套
        "{[(])}",                   # 复杂交叉不匹配
        "a + (b * [c - {d / e}])",  # 混合其他字符
        "",                          # 空字符串
        "(((",                       # 只有左括号
        ")))",                       # 只有右括号
        "({[]})",                    # 正确
    ]

    print("=" * 55)
    print("              括号匹配测试")
    print("=" * 55)

    for expr in test_cases:
        ok, msg = is_bracket_balanced(expr)
        if ok:
            print(f"[OK]  {expr:<30} 匹配正确")
        else:
            print(f"[X]   {expr:<30} {msg}")
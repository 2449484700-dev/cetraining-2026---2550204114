# -*- coding: utf-8 -*-
"""
统计文本文件中每个单词出现的次数。
"""

import re
from collections import Counter


def count_words(filepath):
    """
    统计文件中每个单词出现的次数。

    参数:
        filepath: str — 文本文件路径

    返回:
        dict — {单词: 出现次数}，按次数降序排列

    规则:
        - 忽略大小写（转小写处理）
        - 忽略标点符号，仅保留字母和数字组成的单词
        - 空文件返回空字典
    """
    # 预编译正则，提高复用时的性能
    word_pattern = re.compile(r'[a-zA-Z0-9]+')

    counter = Counter()

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                # 整行转小写后提取所有单词
                words = word_pattern.findall(line.lower())
                counter.update(words)
    except FileNotFoundError:
        print(f"[X] 文件不存在: {filepath}")
        return {}

    # 按出现次数降序排列
    return dict(counter.most_common())


# ============================================================
# 命令行入口：python word_counter.py <文件路径>
# ============================================================
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: python word_counter.py <文件路径>")
        sys.exit(1)

    filepath = sys.argv[1]
    result = count_words(filepath)

    if result:
        print(f"\n{'单词':<20}{'次数':<8}")
        print("-" * 28)
        for word, count in result.items():
            print(f"{word:<20}{count:<8}")
        print(f"\n共 {len(result)} 个不同单词。")
    else:
        print("无结果。")
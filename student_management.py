# -*- coding: utf-8 -*-
"""
学生信息管理系统 - 增删改查（CRUD）菜单
支持的操作：添加学生、删除学生、修改学生信息、查询学生、显示所有学生、退出系统
"""

# ============================================================
# 第 1 部分：数据存储初始化
# ============================================================

# 创建一个空列表，用于存储所有学生信息
# 每个学生用一个字典表示，包含：学号、姓名、年龄、成绩
students = []


# ============================================================
# 第 2 部分：辅助函数
# ============================================================

def safe_input(prompt, allow_empty=False):
    """
    安全的输入函数 — 对 input() 的包装。
    allow_empty=False 时，不允许输入为空，会反复提示直到用户输入内容。
    allow_empty=True  时，允许输入为空（用于修改学生时的"直接回车跳过"场景）。
    返回去除首尾空格后的字符串。
    """
    while True:
        value = input(prompt)
        # .strip() 去除首尾空格和制表符
        value = value.strip()
        if value or allow_empty:
            # 如果不允许为空，value 必须非空才通过
            # 如果 allow_empty=True，则始终通过（空字符串也接受）
            return value
        print("[!] 输入不能为空，请重新输入。")


# ============================================================
# 第 3 部分：功能函数定义
# ============================================================

def add_student():
    """添加学生信息"""
    print("\n" + "=" * 40)
    print("【添加学生】")
    print("=" * 40)

    # 获取用户输入的学生信息，学号不允许为空
    student_id = safe_input("请输入学号: ")

    # 检查学号是否已存在
    for stu in students:
        if stu["学号"] == student_id:
            print(f"[X] 学号 {student_id} 已存在，添加失败！")
            return

    name = safe_input("请输入姓名: ")
    age = safe_input("请输入年龄: ")
    score = safe_input("请输入成绩: ")

    # 将学生信息以字典形式存入列表
    student = {
        "学号": student_id,
        "姓名": name,
        "年龄": age,
        "成绩": score
    }
    students.append(student)
    print(f"[OK] 学生 {name} 添加成功！")


def delete_student():
    """删除学生信息"""
    print("\n" + "=" * 40)
    print("【删除学生】")
    print("=" * 40)

    if not students:
        print("[!] 学生列表为空，无法删除。")
        return

    student_id = safe_input("请输入要删除的学生学号: ")

    # 【Bug 修复】不直接遍历原列表删除，而是先找到要删的元素索引
    # 然后在循环外删除，避免"边遍历边修改列表"的风险
    target = None
    for stu in students:
        if stu["学号"] == student_id:
            target = stu
            break  # 找到后立即退出循环

    if target is not None:
        students.remove(target)
        print(f"[OK] 学号为 {student_id} 的学生已删除！")
    else:
        print(f"[X] 未找到学号为 {student_id} 的学生。")


def update_student():
    """修改学生信息"""
    print("\n" + "=" * 40)
    print("【修改学生信息】")
    print("=" * 40)

    if not students:
        print("[!] 学生列表为空，无法修改。")
        return

    student_id = safe_input("请输入要修改的学生学号: ")

    for stu in students:
        if stu["学号"] == student_id:
            print(f"\n当前信息：学号={stu['学号']}, 姓名={stu['姓名']}, "
                  f"年龄={stu['年龄']}, 成绩={stu['成绩']}")
            print("（直接回车表示不修改该项）")

            # 【Bug 修复】使用 safe_input(..., allow_empty=True)
            # 这样即使用户输入空格也能被 .strip() 处理为 ""，
            # 然后 allow_empty=True 允许空字符串通过，表示"不修改"
            new_name = safe_input("请输入新姓名: ", allow_empty=True)
            if new_name:
                stu["姓名"] = new_name

            new_age = safe_input("请输入新年龄: ", allow_empty=True)
            if new_age:
                stu["年龄"] = new_age

            new_score = safe_input("请输入新成绩: ", allow_empty=True)
            if new_score:
                stu["成绩"] = new_score

            print(f"[OK] 学生 {stu['学号']} 信息修改成功！")
            return

    print(f"[X] 未找到学号为 {student_id} 的学生。")


def query_student():
    """查询单个学生信息"""
    print("\n" + "=" * 40)
    print("【查询学生】")
    print("=" * 40)

    if not students:
        print("[!] 学生列表为空。")
        return

    student_id = safe_input("请输入要查询的学生学号: ")

    for stu in students:
        if stu["学号"] == student_id:
            print(f"\n--- 查询结果 ---")
            print(f"   学号: {stu['学号']}")
            print(f"   姓名: {stu['姓名']}")
            print(f"   年龄: {stu['年龄']}")
            print(f"   成绩: {stu['成绩']}")
            return

    print(f"[X] 未找到学号为 {student_id} 的学生。")


def show_all_students():
    """显示所有学生信息"""
    print("\n" + "=" * 40)
    print("【所有学生信息】")
    print("=" * 40)

    if not students:
        print("[!] 学生列表为空。")
        return

    # 打印表头
    print(f"{'学号':<12}{'姓名':<10}{'年龄':<8}{'成绩':<8}")
    print("-" * 38)

    # 遍历打印每个学生信息
    for stu in students:
        print(f"{stu['学号']:<12}{stu['姓名']:<10}{stu['年龄']:<8}{stu['成绩']:<8}")

    print(f"\n共 {len(students)} 名学生。")


def exit_system():
    """退出系统"""
    print("\n感谢使用学生信息管理系统，再见！")
    # exit() 是 Python 内置函数，用于终止程序运行
    exit()


# ============================================================
# 第 4 部分：菜单显示与主循环
# ============================================================

def show_menu():
    """显示主菜单"""
    print("\n" + "=" * 40)
    print("     学生信息管理系统")
    print("=" * 40)
    print("  1. 添加学生")
    print("  2. 删除学生")
    print("  3. 修改学生信息")
    print("  4. 查询学生")
    print("  5. 显示所有学生")
    print("  0. 退出系统")
    print("=" * 40)


def main():
    """
    主函数 —— 程序的入口点。
    用一个无限循环不断显示菜单，根据用户选择调用对应功能。
    """

    # 预置一些示例数据，方便演示
    students.append({"学号": "001", "姓名": "张三", "年龄": "20", "成绩": "85"})
    students.append({"学号": "002", "姓名": "李四", "年龄": "21", "成绩": "92"})
    students.append({"学号": "003", "姓名": "王五", "年龄": "19", "成绩": "78"})

    # 定义一个字典，将菜单选项的数字（字符串）映射到对应的函数
    # 这是"表驱动"的简单应用 —— 避免写一长串 if-elif 来判断用户选择
    menu_options = {
        "1": add_student,
        "2": delete_student,
        "3": update_student,
        "4": query_student,
        "5": show_all_students,
        "0": exit_system,
    }

    # 主循环：不断显示菜单并等待用户选择
    while True:
        show_menu()
        choice = input("\n请输入您的选择 (0-5): ").strip()

        # 在字典中查找用户的选择
        action = menu_options.get(choice)

        if action:
            action()  # 调用对应的函数
        else:
            print(f"[X] 无效选项 '{choice}'，请输入 0-5 之间的数字。")


# ============================================================
# 第 5 部分：程序入口
# ============================================================

# __name__ 是 Python 的特殊变量
# 当直接运行此文件时，__name__ 的值为 "__main__"
# 当此文件被 import 导入时，__name__ 的值为模块名 "student_management"
# 这个判断确保 main() 只在直接运行时才执行
if __name__ == "__main__":
    main()
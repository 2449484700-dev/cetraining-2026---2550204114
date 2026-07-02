"""
学生信息管理系统 - 增删改查菜单
功能：添加、删除、修改、查询、显示所有学生信息
"""

students = []  # 存储学生信息的列表，每个学生为一个字典


def add_student():
    """添加学生信息"""
    print("\n===== 添加学生信息 =====")
    sid = input("请输入学号: ").strip()
    # 检查学号是否已存在
    for s in students:
        if s["学号"] == sid:
            print(f"学号 {sid} 已存在，添加失败！")
            return
    name = input("请输入姓名: ").strip()
    age = input("请输入年龄: ").strip()
    gender = input("请输入性别: ").strip()
    major = input("请输入专业: ").strip()

    student = {
        "学号": sid,
        "姓名": name,
        "年龄": age,
        "性别": gender,
        "专业": major
    }
    students.append(student)
    print(f"学生 {name} 添加成功！")


def delete_student():
    """删除学生信息"""
    print("\n===== 删除学生信息 =====")
    if not students:
        print("系统中暂无学生信息！")
        return
    sid = input("请输入要删除的学生学号: ").strip()
    for i, s in enumerate(students):
        if s["学号"] == sid:
            del students[i]
            print(f"学号 {sid} 的学生信息已删除！")
            return
    print(f"未找到学号为 {sid} 的学生！")


def update_student():
    """修改学生信息"""
    print("\n===== 修改学生信息 =====")
    if not students:
        print("系统中暂无学生信息！")
        return
    sid = input("请输入要修改的学生学号: ").strip()
    for s in students:
        if s["学号"] == sid:
            print(f"当前信息: 姓名={s['姓名']}, 年龄={s['年龄']}, 性别={s['性别']}, 专业={s['专业']}")
            print("（直接回车表示不修改该项）")
            name = input("请输入新姓名: ").strip()
            age = input("请输入新年龄: ").strip()
            gender = input("请输入新性别: ").strip()
            major = input("请输入新专业: ").strip()
            if name:
                s["姓名"] = name
            if age:
                s["年龄"] = age
            if gender:
                s["性别"] = gender
            if major:
                s["专业"] = major
            print("学生信息修改成功！")
            return
    print(f"未找到学号为 {sid} 的学生！")


def query_student():
    """查询学生信息"""
    print("\n===== 查询学生信息 =====")
    if not students:
        print("系统中暂无学生信息！")
        return
    print("1. 按学号查询")
    print("2. 按姓名查询")
    choice = input("请选择查询方式 (1/2): ").strip()

    if choice == "1":
        sid = input("请输入学号: ").strip()
        found = False
        for s in students:
            if s["学号"] == sid:
                print_student(s)
                found = True
                break
        if not found:
            print(f"未找到学号为 {sid} 的学生！")
    elif choice == "2":
        name = input("请输入姓名: ").strip()
        found = False
        for s in students:
            if s["姓名"] == name:
                print_student(s)
                found = True
        if not found:
            print(f"未找到姓名为 {name} 的学生！")
    else:
        print("无效的选择！")


def print_student(s):
    """打印单个学生信息"""
    print("-" * 30)
    print(f"学号: {s['学号']}")
    print(f"姓名: {s['姓名']}")
    print(f"年龄: {s['年龄']}")
    print(f"性别: {s['性别']}")
    print(f"专业: {s['专业']}")
    print("-" * 30)


def show_all():
    """显示所有学生信息"""
    print("\n===== 所有学生信息 =====")
    if not students:
        print("系统中暂无学生信息！")
        return
    print(f"共有 {len(students)} 名学生:\n")
    for s in students:
        print_student(s)


def show_menu():
    """显示主菜单"""
    print("\n" + "=" * 30)
    print("    学生信息管理系统")
    print("=" * 30)
    print("1. 添加学生信息")
    print("2. 删除学生信息")
    print("3. 修改学生信息")
    print("4. 查询学生信息")
    print("5. 显示所有学生")
    print("0. 退出系统")
    print("=" * 30)


def main():
    """主函数 - 菜单循环"""
    while True:
        show_menu()
        choice = input("请输入您的选择 (0-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            delete_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            query_student()
        elif choice == "5":
            show_all()
        elif choice == "0":
            print("\n感谢使用，再见！")
            break
        else:
            print("无效的选择，请重新输入！")


if __name__ == "__main__":
    main()
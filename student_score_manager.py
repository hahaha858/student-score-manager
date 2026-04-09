def show_menu():
    """显示功能菜单"""
    print("\n===== 学生成绩管理系统 =====")
    print("1. 添加学生信息")
    print("2. 查询所有学生")
    print("3. 根据姓名查询学生")
    print("4. 修改学生成绩")
    print("5. 删除学生")
    print("6. 计算班级平均分")
    print("0. 退出系统")
    return input("请输入操作序号：")


def add_student(students):
    """添加学生信息"""
    name = input("请输入学生姓名：")
    try:
        chinese = float(input("请输入语文成绩："))
        math = float(input("请输入数学成绩："))
        english = float(input("请输入英语成绩："))
    except ValueError:
        print("输入错误，成绩必须是数字！")
        return

    student = {
        "name": name,
        "chinese": chinese,
        "math": math,
        "english": english
    }
    students.append(student)
    print(f"学生 {name} 添加成功！")


def show_all(students):
    """显示所有学生信息"""
    if not students:
        print("暂无学生信息")
        return

    print("\n----- 学生列表 -----")
    for idx, stu in enumerate(students, 1):
        print(f"{idx}. {stu['name']} | 语文：{stu['chinese']} 数学：{stu['math']} 英语：{stu['english']}")


def search_by_name(students):
    """按姓名查找学生"""
    name = input("请输入要查询的学生姓名：")
    for stu in students:
        if stu["name"] == name:
            print(f"\n找到学生：{stu['name']}")
            print(f"语文：{stu['chinese']}  数学：{stu['math']}  英语：{stu['english']}")
            return
    print("未找到该学生")


def modify_score(students):
    """修改学生成绩"""
    name = input("请输入要修改成绩的学生姓名：")
    for stu in students:
        if stu["name"] == name:
            try:
                stu["chinese"] = float(input("新语文成绩："))
                stu["math"] = float(input("新数学成绩："))
                stu["english"] = float(input("新英语成绩："))
                print("修改成功！")
            except ValueError:
                print("成绩必须是数字！")
            return
    print("未找到该学生")


def delete_student(students):
    """删除学生"""
    name = input("请输入要删除的学生姓名：")
    for i in range(len(students)):
        if students[i]["name"] == name:
            del students[i]
            print(f"学生 {name} 已删除")
            return
    print("未找到该学生")


def calc_average(students):
    """计算班级平均分"""
    if not students:
        print("暂无学生数据")
        return

    total_chinese = 0
    total_math = 0
    total_english = 0
    count = len(students)

    for stu in students:
        total_chinese += stu["chinese"]
        total_math += stu["math"]
        total_english += stu["english"]

    print(f"\n班级平均分：")
    print(f"语文：{total_chinese / count:.1f}")
    print(f"数学：{total_math / count:.1f}")
    print(f"英语：{total_english / count:.1f}")


def main():
    students = []
    while True:
        choice = show_menu()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_all(students)
        elif choice == "3":
            search_by_name(students)
        elif choice == "4":
            modify_score(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            calc_average(students)
        elif choice == "0":
            print("感谢使用，再见！")
            break
        else:
            print("输入无效，请重新输入")


if __name__ == "__main__":
    main()
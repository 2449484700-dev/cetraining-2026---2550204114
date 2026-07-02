def calculate_average(numbers):
    """计算列表的平均值"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    # 测试数据
    test_list = [10, 20, 30, 40, 50]
    avg = calculate_average(test_list)
    print(f"列表: {test_list}")
    print(f"平均值: {avg}")
def c_to_f(c:float) -> float:
    """摄氏度转华氏度"""
    return c * 1.8 + 32;
def f_to_c(f:float) -> float:
    """华氏度转摄氏度"""
    return (c - 32) / 1.8
if __name__ == "__main__":
    try:
        c_input = float(input("请输入摄氏度："))
        f_result = c_to_f(c_input)
        print(f"摄氏度转华氏度的结果是：{f_result:.2f}°F")
    except:
        print("输入的数据有误，请重新运行")
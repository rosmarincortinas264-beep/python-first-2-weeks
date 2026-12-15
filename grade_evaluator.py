from collections.abc import Mapping


def get_grade(score:int) -> str:
    if(score >= 90):
        return "A"
    elif(score >= 80):
        return "B"
    elif(score >= 70):
        return "C"
    elif(score >= 60):
        return "D"
    elif(score >= 0):
        return "E"
    else:
        return "非法分数"

def get_grade_cn(score:int) -> str:
    level = get_grade(score)
    Mapping = {
        "A": "优秀",
        "B": "良好",
        "C": "中等",
        "D": "及格",
        "E": "不及格",
        "非法分数": "分数无效"
    }
    return Mapping[level]

if __name__ == "__main__":
    test_score = [-5, 59, 60, 75, 88, 92, 105]
    for s in test_score:
        print(f"分数：{s}对应的等级是：{get_grade(s)}，对应的中文评价是：{get_grade_cn(s)}")
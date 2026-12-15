import random


def guess_game(max_count:int = 7, min_num:int = 1, max_num:int = 100):
    """
    max_count:最大猜测次数
    min_num:随机数下限
    max_num:随机数上限
    """
    target = random.randint(min_num, max_num)
    count = 0
    print(f"游戏开始! 范围{min_num}~{max_num}，最大猜测次数是{max_count}")
    while count < max_count:
        try:
            guess_num = int(input("请输入您猜测的数字："))
            count += 1
            if guess_num == target:
                print(f"恭喜你猜对了，您使用了{count}次机会")
                return True, count
            elif guess_num < target:
                print("您猜测你数字小了")
            else:
                print("您猜测的数字大了")
        except:
            print("您输入的数字有误，请重新运行")

if __name__ == "__main__":
    guess_game()
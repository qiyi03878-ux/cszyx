import random

def guess_number():
    answer = random.randint(1, 100)
    attempts = 0

    print("===== 猜数字游戏 =====")
    print("我已经想好了一个 1～100 之间的数字！")
    print("快来猜猜看吧！")

    while True:
        try:
            guess = int(input("请输入你猜的数字："))
            attempts += 1

            if guess < 1 or guess > 100:
                print("请输入 1～100 之间的数字！")
            elif guess > answer:
                print("猜大了，再试一次！")
            elif guess < answer:
                print("猜小了，再试一次！")
            else:
                print(f"恭喜你，猜对了！答案就是 {answer}！")
                print(f"你一共猜了 {attempts} 次。")
                break

        except ValueError:
            print("请输入有效的整数！")

guess_number()

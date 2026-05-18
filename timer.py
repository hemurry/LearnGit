import time

def countdown(seconds):
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        print(f"\r{mins:02d}:{secs:02d}", end="")
        # 加注释：打印倒计时时间
        time.sleep(1)
        seconds -= 1
    print("\r现在时间已经到！  ")

def main():
    try:
        total = int(input("请输入倒计时秒数: "))
        countdown(total)
    except ValueError:
        print("请输入有效的数字！")


if __name__ == "__main__":
    main()

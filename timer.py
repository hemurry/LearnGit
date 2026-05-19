import time

def countdown(seconds):
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        print(f"\r{mins:02d}:{secs:02d}", end="")
        # 加注释：打印倒计时时间
        time.sleep(1)
        seconds -= 1
    print("\r  你好到了！  ")
    for _ in range(3):
        print("\a", end="", flush=True)
        time.sleep(0.3)

def parse_time(text):
    if ":" in text:
        parts = text.split(":")
        return int(parts[0]) * 60 + int(parts[1])
    return int(text)

    print("\r现在时间已经到！  ")

    for _ in range(3):
        print("\a", end="", flush=True)
        time.sleep(0.3)

def parse_time(text):
    if ":" in text:
        parts = text.split(":")
        return int(parts[0]) * 60 + int(parts[1])
    return int(text)


def main():
    try:
        raw = input("请输入倒计时 (秒 或 分:秒): ")
        total = parse_time(raw)
        countdown(total)
    except ValueError:
        print("格式错误！请输秒数（如 90）或 分:秒（如 1:30）")


if __name__ == "__main__":
    main()
print('main 分支的修改')
print('feature 分支的修改')

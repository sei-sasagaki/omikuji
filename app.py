import random
import time

unsei_list = ["大吉", "吉", "凶"]

again = "y"
# unsei_index = random.randint(0, len(unsei_list) - 1)
while again == "y":
    result = random.choice(unsei_list)

    print("今日の運勢は", end="", flush=True)

    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)

    time.sleep(1)
    # print(f"{unsei_list[unsei_index]}")
    print(f"{result}", flush=True)

    time.sleep(1)
    again = input("もう一度おみくじを引きますか？(y/n)")

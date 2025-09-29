import time

def find_coins_greedy (amount):
    coins = [50, 25, 10, 5, 2, 1]
    answer = {}

    for coin in coins:
        if amount >= coin:
            quantity = amount // coin
            answer[coin] = quantity
            amount -= quantity * coin

    return answer


def find_min_coins(amount: int) -> dict:
    coins = [50, 25, 10, 5, 2, 1]
    # dp[i] = мінімальна кількість монет для i
    dp = [0] + [float('inf')] * amount
    # last_coin[i] = остання монета, якою ми формували dp[i]
    last_coin = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0 and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin
    
    # Відновлення рішення
    result = {}
    i = amount
    while i > 0:
        coin = last_coin[i]
        result[coin] = result.get(coin, 0) + 1
        i -= coin
    return result


# Тест функцій
number = int(input("Введіть значення решти:"))
repeat = int(input("Введіть значення повторів для усереднення:"))

start_greedy = time.time()
for i in range(repeat-1):
    find_coins_greedy(number)

print(find_coins_greedy(number))
taked_time_greedy = time.time() - start_greedy
print("Жадібний алгоритм зайняв:", {taked_time_greedy / repeat}, "секунд")


start_dynamic = time.time()
for i in range(repeat-1):
    find_min_coins(number)

print(find_min_coins(number))
taked_time_dynamic = time.time() - start_dynamic
print("Динамічний алгоритм зайняв:", {taked_time_dynamic / repeat}, "секунд")

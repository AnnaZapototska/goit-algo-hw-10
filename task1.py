import time


def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}

    for coin in coins:
        count = amount // coin

        if count > 0:
            result[coin] = count
            amount -= coin * count

    return result


def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]

    dp = [float('inf')] * (amount + 1)
    used_coins = [0] * (amount + 1)

    dp[0] = 0

    for coin in coins:
        for i in range(coin, amount + 1):

            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                used_coins[i] = coin

    result = {}

    while amount > 0:
        coin = used_coins[amount]

        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1

        amount -= coin

    return result


# TEST
amount = 113

print("Greedy algorithm:")
print(find_coins_greedy(amount))

print("\nDynamic programming:")
print(find_min_coins(amount))

# SPEED TEST
test_amount = 100000

print("\n-------------------------")
print("SPEED TEST")
# Greedy test
start_time = time.time()

find_coins_greedy(test_amount)

greedy_time = time.time() - start_time

print(f"Greedy algorithm time: {greedy_time:.10f} seconds")


# Dynamic programming test
start_time = time.time()

find_min_coins(test_amount)

dp_time = time.time() - start_time

print(f"Dynamic programming time: {dp_time:.10f} seconds")
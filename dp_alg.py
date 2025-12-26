from collections import defaultdict

def find_min_coins(money):
    coins = [1, 2, 5, 10, 25, 50]
    dp = [0 for _ in range(money + 1)]
    last = [0 for _ in range(money + 1)]

    for i in range(1, money + 1):
        dp[i] = float('inf')

    for i in range(1, money + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last[i] = coin
    
    result = defaultdict(int)
    current = money

    while current > 0:
        coin = last[current]
        result[coin] += 1
        current -= coin
    return result

money = 113 # {1: 1, 2: 1, 10: 1, 50: 2}

print(find_min_coins(money))
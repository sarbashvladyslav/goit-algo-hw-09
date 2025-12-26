def find_coins_greedy(money):
    coins = [50, 25, 10, 5, 2, 1]
    change = dict()
    
    for coin in coins:
        while coin <= money:
            money-=coin
            if coin not in change:
                change[coin] = 1
            else:
                change[coin] += 1
    return change

money = 113 # {50: 2, 10: 1, 2: 1, 1: 1}

print(find_coins_greedy(money))

from typing import Dict, List

COINS: List[int] = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount: int, coins: List[int] = None) -> Dict[int, int]:
    """
    Жадібний алгоритм розміну суми на монети.
    Повертає словник {номінал: кількість}. Використовує найбільші монети спочатку.
    Часова складність: O(k), де k — кількість номіналів.
    """
    if coins is None:
        coins = COINS
    if amount < 0:
        raise ValueError("amount must be non-negative")
    result: Dict[int, int] = {}
    for c in sorted(coins, reverse=True):
        if amount == 0:
            break
        cnt, amount = divmod(amount, c)
        if cnt:
            result[c] = cnt
    return result

def find_min_coins(amount: int, coins: List[int] = None) -> Dict[int, int]:
    """
    Динамічне програмування для пошуку мін. кількості монет.
    Повертає словник {номінал: кількість} для оптимального розміну.
    Часова складність: O(k * amount), пам'ять: O(amount).
    """
    if coins is None:
        coins = COINS
    if amount < 0:
        raise ValueError("amount must be non-negative")
    # dp[s] = мінімальна к-сть монет для суми s
    # parent[s] = монета, що останньою додається, щоб отримати dp[s]
    INF = amount + 1
    dp = [0] + [INF] * amount
    parent = [0] * (amount + 1)
    for s in range(1, amount + 1):
        best = INF
        best_coin = 0
        for c in coins:
            if c <= s and dp[s - c] + 1 < best:
                best = dp[s - c] + 1
                best_coin = c
        dp[s] = best
        parent[s] = best_coin
    if dp[amount] == INF:
        raise ValueError("Неможливо розміняти дану суму заданими монетами")
    # Відновлення розв'язку
    res: Dict[int, int] = {}
    s = amount
    while s > 0:
        c = parent[s]
        res[c] = res.get(c, 0) + 1
        s -= c
    # Сортуємо ключі для стабільності (не обов'язково)
    return dict(sorted(res.items()))

if __name__ == "__main__":
    for x in [113, 999, 2025]:
        greedy = find_coins_greedy(x)
        dp = find_min_coins(x)
        print(f"amount={x}\n greedy={greedy}\n dp={dp}\n")

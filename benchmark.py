
import time
import random
from statistics import mean
from coins import find_coins_greedy, find_min_coins, COINS

def bench(amounts, repeats=5):
    g_times = []
    dp_times = []
    for amt in amounts:
        # Greedy
        t0 = time.perf_counter()
        for _ in range(repeats):
            find_coins_greedy(amt, COINS)
        g_times.append(time.perf_counter() - t0)
        # DP
        t0 = time.perf_counter()
        for _ in range(repeats):
            find_min_coins(amt, COINS)
        dp_times.append(time.perf_counter() - t0)
    return g_times, dp_times

if __name__ == "__main__":
    random.seed(123)
    amounts = [10, 100, 500, 1000, 2000, 5000, 10_000]
    g_times, dp_times = bench(amounts, repeats=3)
    print("amount\tgreedy_time(s)\tdp_time(s)")
    for a, gt, dt in zip(amounts, g_times, dp_times):
        print(f"{a}\t{gt:.6f}\t{dt:.6f}")

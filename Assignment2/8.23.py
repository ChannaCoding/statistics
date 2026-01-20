import math
p = 0.65
sample_sizes = [10, 20, 30, 50, 100, 200]
for n in sample_sizes:
    mean_p = p
    std_p = math.sqrt(p * (1 - p) / n)
    print(f"n={n}, mean={mean_p}, std={std_p:.3f}")

#--------------------------------8.11----------------------------------------
import math
normal_threshold = 30

print("8.11 Approx Normal:")
for n in sample_sizes:
    approx_normal = n >= normal_threshold
    print(f"n={n} -> approx normal? {approx_normal}")

print()

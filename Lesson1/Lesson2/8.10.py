#--------------------------------8.11----------------------------------------

sample_sizes = [9, 15, 36, 50, 100, 400]   # MUST define this first
normal_threshold = 30

print("8.11 Approx Normal:")
for n in sample_sizes:
    approx_normal = n >= normal_threshold
    print(f"n={n} -> approx normal? {approx_normal}")

print()

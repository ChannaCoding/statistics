# Determine which sample sizes produce an approximately normal sampling distribution

sample_sizes = [9, 15, 36, 50, 100, 400]

normal_sizes = []

for n in sample_sizes:
    if n >= 30:
        normal_sizes.append(n)

print("Sample sizes with approximately normal sampling distribution:")
print(normal_sizes)

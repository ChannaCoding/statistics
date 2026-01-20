import math
from scipy.stats import norm

# Sample size
n = 1000

# Part (a): 90% CI

x1 = 650
p_hat1 = x1 / n
z_90 = norm.ppf(0.95)  # 90% confidence level

margin1 = z_90 * math.sqrt((p_hat1 * (1 - p_hat1)) / n)
ci1 = (p_hat1 - margin1, p_hat1 + margin1)

print("Part (a): 90% Confidence Interval")
print(f"Sample proportion: {p_hat1:.3f}")
print(f"90% CI: ({ci1[0]:.3f}, {ci1[1]:.3f})")

# Part (b): 95% CI
x2 = 460
p_hat2 = x2 / n
z_95 = norm.ppf(0.975)  # 95% confidence level

margin2 = z_95 * math.sqrt((p_hat2 * (1 - p_hat2)) / n)
ci2 = (p_hat2 - margin2, p_hat2 + margin2)

print("\nPart (b): 95% Confidence Interval")
print(f"Sample proportion: {p_hat2:.3f}")
print(f"95% CI: ({ci2[0]:.3f}, {ci2[1]:.3f})")
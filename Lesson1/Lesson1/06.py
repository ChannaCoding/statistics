from scipy.stats import norm
mean = 99.8
std = 0.1
a = 1 - norm.cdf(100, mean, std)
b = norm.cdf(100.05, mean, std) - norm.cdf(99.95, mean, std)

print(f"a. The Probability of P(x > 100) = {a}")
print(f"b. The Probability of P(99.95 < x < 100.05) = {b}") 
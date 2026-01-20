from scipy.stats import norm
import math

mean = 0.5
std = 0.02
n = 36

se = std / math.sqrt(n)

lower = 0.49
upper = 0.51

p_lower = norm(mean, se).cdf(lower)
p_upper = 1 - norm(mean, se).cdf(upper)

total_probability = p_lower + p_upper
print("P(x < 0.49) =", p_lower)
print("P(x > 0.51) =", p_upper)
print("Total Probability of Unnecessary Shutdown =", total_probability)

from scipy.stats import norm
import math

n = 64
mean = 40
std = 5

mean_40 = mean
std_40 = std / math.sqrt(n)

print("a. n = 64, mean_40 =", mean_40, "; std_40 =", std_40)

print("b. P(mean-0.5 < x < mean+0.5) =",
      norm(mean_40, std_40).cdf(mean + 0.5) -
      norm(mean_40, std_40).cdf(mean - 0.5))

print("c. P(x < mean-0.7 or x > mean+0.7) =",
      norm(mean_40, std_40).cdf(mean - 0.7) +
      (1 - norm(mean_40, std_40).cdf(mean + 0.7)))

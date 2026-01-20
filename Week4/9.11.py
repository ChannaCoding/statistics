
import math
from scipy.stats import norm

# Given values
p_hat = 0.5
n_values = [100, 400] 
confidence_level = 0.95
alpha = 1 - confidence_level
z = norm.ppf(1 - alpha/2)

print("Exercise 9.11: Different Sample Sizes")
for n in n_values:
    SE = math.sqrt(p_hat * (1 - p_hat) / n)
    ME = z * SE
    CI_lower = p_hat - ME
    CI_upper = p_hat + ME
    print(f"n={n}: 95% CI: {CI_lower:.3f} to {CI_upper:.3f} (SE={SE:.3f}, ME={ME:.3f})")
print("The sample size n=100 results in a wider confidence interval than n=400 because smaller sample size gives a larger standard error.")
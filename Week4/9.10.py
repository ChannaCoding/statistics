
import math
from scipy.stats import norm

# Given values
p_hat = 0.5
n = 100
confidence_levels = [0.90, 0.95]

print("Exercise 9.10: Different Confidence Levels")
for cl in confidence_levels:
    alpha = 1 - cl
    z = norm.ppf(1 - alpha/2)  # z_alpha/2
    SE = math.sqrt(p_hat * (1 - p_hat) / n)
    ME = z * SE
    CI_lower = p_hat - ME
    CI_upper = p_hat + ME
    print(f"{int(cl*100)}% CI: {CI_lower:.3f} to {CI_upper:.3f} (SE={SE:.3f}, ME={ME:.3f})")
print("The 95% confidence interval is wider than the 90% confidence interval because it uses a larger z-value.")
from scipy.stats import t
import numpy as np

# Inputs
x_bar = 14.76
s = 16.54
n = 500
confidence = 0.95

# Standard Error calculation
stE = s / np.sqrt(n)

# Confidence Interval
ci = t.interval(confidence, df=n-1, loc=x_bar, scale=stE)

print("a.95% Confidence Interval:",ci)

# b
print("b. Why t-CI is reasonable:")
print(" - Large sample size n = 500")
print(" - Central Limit Theorem → sample mean approx normal\n")

# c​
stE = s / np.sqrt(n)
ci = t.interval(confidence, df=n-1, loc=x_bar, scale=stE)

print("c. 95% Confidence Interval:")
print(f" - 95% CI: ({ci[0]:.2f}, {ci[1]:.2f})")
print(f" - Interpretation: mean volunteer hours ~ between {ci[0]:.2f} and {ci[1]:.2f} hours")

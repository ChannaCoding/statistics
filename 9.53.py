import math
from scipy.stats import norm

# Given values
range_values = 700 - 50          
margin_error = 10                
confidence_level = 0.95          
sigma = range_values / 4
print(f"Estimated standard deviation: {sigma:.2f}")

alpha = 1 - confidence_level
z = norm.ppf(1 - alpha/2)
print(f"Z-value for 95% confidence: {z:.2f}")

n = (z * sigma / margin_error) ** 2
n = math.ceil(n)  
print(f"Required sample size: {n}")
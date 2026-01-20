from scipy.stats import norm
import math

n = 200
threshold = 0.02

p_a = 0.05
sd_a = math.sqrt(p_a * (1 - p_a) / n)
z_a = (threshold - p_a) / sd_a
prob_a = 1 - norm.cdf(z_a)   

p_b = 0.10
sd_b = math.sqrt(p_b * (1 - p_b) / n)
z_b = (threshold - p_b) / sd_b
prob_b = norm.cdf(z_b)      

print(f"(a) Probability shipment is returned (p = {p_a}): {prob_a:.4f}")
print(f"(b) Probability shipment is NOT returned (p = {p_b}): {prob_b:.6f}")

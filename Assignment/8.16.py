from scipy.stats import norm
import math

n = 16        
mean = 150      
std = 27       
weight_limit = 2500

mean_150 = mean
std_150 = std / math.sqrt(n)
x_bar = weight_limit / n
probability_exceeded = 1 - norm(mean_150, std_150).cdf(x_bar)

print("a. mean_150= ",mean_150);
print("b. std_150 =", std_150);
print("c.x_bar =", x_bar);
print("d. probability_exceeded =", probability_exceeded);

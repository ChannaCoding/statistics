# Blue Book (Page 439
import math

mu = 100
std = 10
simple_sizes = [9, 15, 36, 50, 100, 400]

for n in simple_sizes:
    mean_sample = mu
    std_sample = std / math.sqrt(n)
    
    print(f"n={n}: mean = {mean_sample}, standard deviation = {std_sample}")
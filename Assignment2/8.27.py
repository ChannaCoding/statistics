import math
p = 1 / 200      
n = 100    
mean_p_hat = p
std_p_hat = math.sqrt(p * (1 - p) / n)

print("a:")
print(f"Mean of p-hat = {mean_p_hat:.5f}")
print(f"Standard deviation of p-hat = {std_p_hat:.5f}\n")

np_val = n * p
nq_val = n * (1 - p)
is_normal = np_val >= 10 and nq_val >= 10

print("b:")
print(f"n*p = {np_val:.2f}, n*(1-p) = {nq_val:.2f}")
print("Approximately normal?" , "Yes" if is_normal else "No", "\n")

min_n = math.ceil(10 / p)
print("c:")
print(f"Smallest n for approximate normality: {min_n}")

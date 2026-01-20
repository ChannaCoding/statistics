import math

# Given values
ME = 0.05     
z = 1.96          

# Part (a): Using preliminary estimate p = 0.63
p1 = 0.63
n1 = (z**2 * p1 * (1 - p1)) / (ME**2)
n1 = math.ceil(n1)

# a: Using conservative value p = 0.5
p2 = 0.5
n2 = (z**2 * p2 * (1 - p2)) / (ME**2)
n2 = math.ceil(n2)

print("a.Using p = 0.63")
print("Required sample size =", n1, "\n")

print("b.Using p = 0.5 ")
print("Required sample size =", n2, "\n")

print("Sample size using p = 0.5 is larger than using p = 0.63.\n")

# b: Recommendation
print("b - Recommendation")
print("Recommended sample size =", n2)
print("Reason: p = 0.5 is conservative and guarantees the margin of error will not exceed 0.05.")

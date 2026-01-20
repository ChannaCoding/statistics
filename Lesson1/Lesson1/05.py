from scipy.stats import norm
mean= 16
std= 2
a = 1 - norm.cdf(19, mean, std)

b= norm.ppf(0.10, mean, std)

c= norm.cdf(14.5, mean, std)*100;
d= norm.cdf(17, mean, std) - norm.cdf(14.5, mean, std)
print(f"a. The Probability of P(x > 19) = {a}")
print(f"b. The 10th percentile of the lifetimes = {b}")
print(f"c. The percentile for a lifetime of 14.5 hours = {c} %")
print(f"d. The Probability of P(14.5 < x < 17) = {d}")

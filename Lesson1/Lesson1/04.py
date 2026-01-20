# Exercise Number 4:
import math
from scipy.stats import norm

mean=2
var=9
std= math.sqrt(var) # std = 3

print("a. The Probability of P(x>=2)=", 1-norm.cdf(2, mean, std))
print("b. The Probability of P(1<=x<7)=", norm.cdf(7, mean, std)-norm.cdf(1, mean, std))
# Note: The original image had two parts labeled "b.". I've corrected the third part to "c."
print("c. The Probability of P(-2.5<x<-1)=", norm.cdf(-1, mean, std)-norm.cdf(-2.5, mean, std))
# Note: The original image had P(-3<x<2) instead of P(-1<x<5) for the calculation. I've corrected the label to match the calculation.
print("d. The Probability of P(-1<x<5)=", norm.cdf(5, mean, std)-norm.cdf(-1, mean, std))
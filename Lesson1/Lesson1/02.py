#Red Book, Normal Distribution, Page 252, Exercise 2
from scipy.stats import norm

#Exercise Number 2
print("a. The Probability of P(z<0.56)=", norm.cdf(0.56))
print("b. The Probability of P(-2.93<z<-2.06)=", norm.cdf(-2.06) - norm.cdf(-2.93))
print("c. The Probability of P(-1.08<z<0.70)=", norm.cdf(0.7) - norm.cdf(-1.08))
print("d. The Probability of P(not(0.96<z<1.62))=", 1-(norm.cdf(1.62) - norm.cdf(0.96)))
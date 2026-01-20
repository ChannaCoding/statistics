from scipy.stats import norm
prob_a = 1 - norm.cdf(-0.85)
prob_b = norm.cdf(1.30) - norm.cdf(0.40)

prob_c = norm.cdf(0.90) - norm.cdf(-0.30)

prob_d = 1 - (norm.cdf(-0.45) - norm.cdf(-1.50))

print("a. The Probability of P(z > -0.85)=", prob_a)
print("b. The Probability of P(0.40 < z < 1.30)=", prob_b)
print("c. The Probability of P(-0.30 < z < 0.90)=", prob_c)
print("d. The Probability of P(not(-1.50 <z< -0.45))=", prob_d)
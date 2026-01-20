
#Exercise 9.12
from scipy.stats import norm

print("a. Z Critical value for 95% =" , -norm.ppf((1-0.95)/2))
print("b. Z Critical value for 90% =" , -norm.ppf((1-0.90)/2))
print("c. Z Critical value for 99% =" , -norm.ppf((1-0.99)/2))
print("d. Z Critical value for 80% =" , -norm.ppf((1-0.80)/2))
print("e. Z Critical value for 85% =" , -norm.ppf((1-0.85)/2))
from scipy.stats import t
import numpy as np

data = [27, 28, 24, 26, 27, 25, 25, 24, 24, 24, 25, 28,
        22, 25, 24, 28, 27, 26, 31, 25, 28, 27, 27, 25]

data_array = np.array(data)
n = len(data_array)
x_bar = np.mean(data_array)
s = np.std(data_array, ddof=1)

confidence_level = 0.90
alpha = 1 - confidence_level
df = n - 1
t_critical = t.ppf(1 - alpha/2, df)
stE = s / np.sqrt(n)

lower_limit = x_bar - t_critical * stE
upper_limit = x_bar + t_critical * stE

print("a. Sample Mean is:", x_bar)
print("a. 90% Confidence Interval is: (", lower_limit, ",", upper_limit, ")")
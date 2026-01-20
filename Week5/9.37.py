from scipy import stats
# a.
cl = 0.95  # Changed from 0.90 to 0.95
n = 17
alpha = 1 - cl
df = n - 1

# This finds the upper tail critical value
t_critical = stats.t.ppf(1 - alpha/2, df)

print(f"a. T critical value 95%, n={n} is {t_critical:.3f}")
# b.
cl = 0.90
n = 12
alpha = 1 - cl
df = n - 1

t_critical = stats.t.ppf(1 - alpha/2, df)
print(f"b. T critical value 90%, n={n} is {t_critical:.3f}")

# c.
cl = 0.99
n = 24
alpha = 1 - cl
df = n - 1

t_critical = stats.t.ppf(1 - alpha/2, df)
print(f"c. T critical value 99%, n={n} is {t_critical:.3f}")

# d.
cl = 0.90
n = 25
alpha = 1 - cl
df = n - 1

t_critical = stats.t.ppf(1 - alpha/2, df)
print(f"d. T critical value 90%, n={n} is {t_critical:.3f}")

# e.
cl = 0.90
n = 13
alpha = 1 - cl
df = n - 1

t_critical = stats.t.ppf(1 - alpha/2, df)
print(f"e. T critical value 90%, n={n} is {t_critical:.3f}")

# f.
cl = 0.95
n = 10
alpha = 1 - cl
df = n - 1

t_critical = stats.t.ppf(1 - alpha/2, df)
print(f"f. T critical value 95%, n={n} is {t_critical:.3f}")

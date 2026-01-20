from statsmodels.stats.proportion import proportion_confint

# Confidence Level
cl = 0.90

# a. For Students
# n = 8347, p_hat = 0.31 -> count = 0.31 * 8347
n_students = 8347
count_students = 0.31 * n_students
ci_students = proportion_confint(count=count_students, nobs=n_students, alpha=1-cl, method='normal')
print('a. 90% Confidence interval for students =', ci_students)

# b. For Parents
# n = 2087, p_hat = 0.51 -> count = 0.51 * 2087
n_parents = 2087
count_parents = 0.51 * n_parents
ci_parents = proportion_confint(count=count_parents, nobs=n_parents, alpha=1-cl, method='normal')
print('b. 90% Confidence interval for parents =', ci_parents)

print("c.The confidence interval for parents is wider because it has both a smaller sample size and a sample proportion closer to 0.5, both of which increase the margin of error.")
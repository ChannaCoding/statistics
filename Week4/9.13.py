def check_sample_size(n, p_hat):
    """
    Checks if the sample size is large enough for a 
    proportion confidence interval.
    """
    successes = n * p_hat
    failures = n * (1 - p_hat)
    
    is_large_enough = successes >= 10 and failures >= 10
    
    return {
        "n": n,
        "p_hat": p_hat,
        "expected_successes": round(successes, 2),
        "expected_failures": round(failures, 2),
        "appropriate": is_large_enough
    }

# Example combinations (You can replace these with your specific values)
combinations = [
    (100, 0.50),  # Example A
    (50, 0.10),   # Example B
    (200, 0.02),  # Example C
]

print(f"{'n':<6} | {'p_hat':<8} | {'Success':<8} | {'Failure':<8} | {'Appropriate?'}")
print("-" * 60)

for n, p_hat in combinations:
    res = check_sample_size(n, p_hat)
    status = "YES" if res['appropriate'] else "NO"
    print(f"{res['n']:<6} | {res['p_hat']:<8} | {res['expected_successes']:<8} | {res['expected_failures']:<8} | {status}")
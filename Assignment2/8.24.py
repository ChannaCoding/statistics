import math
sample_size = [10, 20, 30, 50, 100, 200]

def normal_approx(label, sam_size, p):
    print(f"{label}: Checking normal approximation for p = {p}\n")
    print("n\tnp\tn(1-p)\t Approximately Normal?")
    for n in sample_size:
        np = n * p
        n1p = n * (1 - p)
        is_normal = "Yes" if np >= 10 and n1p >= 10 else "No"
        print(f"{n}\t{np:.1f}\t{n1p:.1f}\t{is_normal}")
    print("\n")

normal_approx("a", sample_size, 0.65)
normal_approx("b", sample_size, 0.2)
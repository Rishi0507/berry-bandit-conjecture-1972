import sys, numpy as np
from longD2 import D
g = 0.01
ns = [20, 40, 80, 160, 320]
print("p s1 | D_n/gap at", ns, "| slope per doubling (last)")
for p in [0.05, 0.15, 1/3, 0.5, 0.7, 0.9]:
    for s1 in [0.5, 1, 3, 10]:
        v = [D(n, p*s1, (1-p)*s1, p*(s1+g), (1-p)*(s1+g))/g for n in ns]
        print(f"{p:.3f} {s1:5.1f} | " + " ".join(f"{x:8.4f}" for x in v) + f" | {v[-1]-v[-2]:+.4f}", flush=True)

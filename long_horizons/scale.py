from longD2 import D
p = 1/3
for (s1, g, base) in [(2, 0.4, 40), (2, 0.4, 20)]:
    for k in [1, 2, 4, 8, 16]:
        S, G, n = s1*k, g*k, base*k
        if n > 640: break
        v = D(n, p*S, (1-p)*S, p*(S+G), (1-p)*(S+G))
        print(f"k={k:2d} s1={S:5.1f} gap={G:5.2f} n={n:4d} D={v:.6e} D*sqrt(s1)={v*S**0.5:.6e}", flush=True)

from scipy.stats import binom
n = 10 
p = 0.5

for k in range(0, n + 1):
    prob = binom.pmf(k, n, p)
    print(f'P(X = {k} = {prob:.4f})')
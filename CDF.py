from scipy.stats import binom

n = 10
p = 0.5
k = 6

prob_more_than_6 = 1 - binom.cdf(k, n, p)

print(f'Probability of Getting More Than 6 Heads = {prob_more_than_6:.4f}')
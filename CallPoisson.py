from scipy.stats import binom

lambda_calls = 15

prob_more_than_20 = 1 - poisson.cdf(20, lambda_calls)
print(f'Probability of More Than 20 Calls = {prob_more_than_20:.4f}')

prob_17_to_21 = poisson.cdf(21, lambda_calls) - poisson.cdf(16, lambda_calls)
print(f'Probability of 17 to 21 Calls = {prob_17_to_21:.4f}')
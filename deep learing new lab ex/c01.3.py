
import numpy as np
from scipy.stats import norm, binom

# Probability Distribution - Normal Distribution
data = np.array([10, 12, 14, 16, 18, 20])

mean = np.mean(data)
std = np.std(data)

print("Mean:", mean)
print("Standard Deviation:", std)

# Normal Distribution Probability
probability = norm.cdf(15, mean, std)
print("Normal Distribution Probability:", probability)

# Binomial Distribution
n = 10
p = 0.5
x = 5

binomial_prob = binom.pmf(x, n, p)
print("\nBinomial Probability:", binomial_prob)

# Bayes' Theorem
P_A = 0.01
P_B_given_A = 0.90
P_B_given_not_A = 0.05

P_not_A = 1 - P_A

P_B = (P_B_given_A * P_A) + (P_B_given_not_A * P_not_A)

P_A_given_B = (P_B_given_A * P_A) / P_B

print("\nBayes' Theorem:")
print("P(A|B) =", P_A_given_B)

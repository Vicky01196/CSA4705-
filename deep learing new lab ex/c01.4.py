
import numpy as np
from scipy.stats import entropy

# Define probability distributions
P = np.array([0.4, 0.3, 0.3])
Q = np.array([0.2, 0.5, 0.3])

# Calculate Entropy
H_P = entropy(P, base=2)

# Calculate Cross Entropy
Cross_Entropy = -np.sum(P * np.log2(Q))

# Calculate KL Divergence
KL_Divergence = entropy(P, Q, base=2)

# Display Results
print("Probability Distribution P:", P)
print("Probability Distribution Q:", Q)

print("\nEntropy:", H_P)
print("Cross Entropy:", Cross_Entropy)
print("KL Divergence:", KL_Divergence)

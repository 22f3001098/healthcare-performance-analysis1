# analysis.py
# Author: 22f3001098@ds.study.iitm.ac.in

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Quarterly Patient Satisfaction Scores
data = {
    'Quarter': ['Q1', 'Q2', 'Q3', 'Q4'],
    'Score': [-2.83, -0.02, 6.7, 2.85]
}

df = pd.DataFrame(data)

# Compute average
average_score = df['Score'].mean()
print(f"Average Patient Satisfaction Score: {average_score:.2f}")

# Industry benchmark
industry_target = 4.5

# Visualization
sns.set(style="whitegrid")
plt.figure(figsize=(8,5))
plt.plot(df['Quarter'], df['Score'], marker='o', label='Patient Score')
plt.axhline(y=industry_target, color='r', linestyle='--', label='Industry Target (4.5)')
plt.title('Quarterly Patient Satisfaction Score vs Industry Target')
plt.ylabel('Satisfaction Score')
plt.xlabel('Quarter')
plt.ylim(min(df['Score']) - 1, max(df['Score']) + 1)
plt.legend()
plt.tight_layout()
plt.savefig('patient_satisfaction_trend.png')
plt.show()

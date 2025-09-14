import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Generate synthetic data
np.random.seed(42)
n_samples = 100
data = {
    'sleep_duration': np.random.normal(loc=7, scale=1.5, size=n_samples),
    'wearable_activity': np.random.randint(0, 100, size=n_samples),
    'heart_rate': np.random.normal(loc=65, scale=10, size=n_samples),
    'sleep_stage': np.random.choice(['N1', 'N2', 'N3', 'REM', 'Wake'], size=n_samples),
    'sleep_efficiency': np.random.uniform(low=80, high=100, size=n_samples)
}
df = pd.DataFrame(data)

# Exploratory Data Analysis
print("Descriptive Statistics:\n", df.describe())

#Correlation Analysis
correlation_matrix = df.corr()
print("\nCorrelation Matrix:\n", correlation_matrix)

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm')
plt.title('Correlation Matrix of Sleep Variables')
plt.show()


#Distribution of Sleep Stages
plt.figure(figsize=(8, 6))
sns.countplot(x='sleep_stage', data=df)
plt.title('Distribution of Sleep Stages')
plt.show()


#Relationship between Sleep Duration and Sleep Efficiency
plt.figure(figsize=(8, 6))
sns.scatterplot(x='sleep_duration', y='sleep_efficiency', data=df)
plt.title('Sleep Duration vs. Sleep Efficiency')
plt.show()

#Statistical test for correlation (example: Pearson's r)
correlation, p_value = stats.pearsonr(df['sleep_duration'], df['sleep_efficiency'])
print(f"\nPearson's r correlation between sleep duration and sleep efficiency: r = {correlation:.2f}, p = {p_value:.3f}")

#Further analysis could include more visualizations, statistical tests, and potentially machine learning models for sleep stage classification.  This is a basic example.  Error handling and data cleaning would be necessary for real-world data.
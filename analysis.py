import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create 'output' folder if it doesn't exist
if not os.path.exists('output'):
    os.makedirs('output')

# Read dataset
df = pd.read_csv('accident.csv')

# Top 5 states by accident count
top_states = df['State'].value_counts().head()
plt.figure(figsize=(8, 6))
sns.barplot(x=top_states.index, y=top_states.values, palette='coolwarm')
plt.title('Top 5 States by Accident Count', fontsize=14)
plt.xlabel('State')
plt.ylabel('Number of Accidents')
plt.savefig('output/top_states_accidents.png')
plt.close()

# Severity count plot
plt.figure(figsize=(8, 6))
sns.countplot(x='Severity', data=df, palette='viridis')
plt.title('Accident Severity Distribution', fontsize=14)
plt.savefig('output/severity_distribution.png')
plt.close()
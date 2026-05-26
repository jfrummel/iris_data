import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

# Load the dataset
data = sns.load_dataset('iris')

# Display the first few rows of the dataset
print(data.head())

# Visualize the dataset
sns.pairplot(data, hue='species')
plt.show()

# Summarize the dataset
print(data.describe())
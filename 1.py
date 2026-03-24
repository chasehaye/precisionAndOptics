import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("adult.csv")
df['income'] = df['income'].str.strip()

age_less_50k = df[df['income'] == '<=50K']['age']
age_more_50k = df[df['income'] == '>50K']['age']

plt.boxplot([age_less_50k, age_more_50k],
            labels=['<=50K', '>50K'],
            patch_artist=True,
            showmeans=True,
            showfliers=False)

plt.title("Figure 1 -> Age Distribution by Income Classification")
plt.xlabel("Income Classification")
plt.ylabel("Age")
plt.show()
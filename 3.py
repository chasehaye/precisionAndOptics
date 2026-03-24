import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("adult.csv")
df['income'] = df['income'].str.strip()

hour_bins = [0, 20, 40, 60, 100]
hour_labels = ['0-20', '21-40', '41-60', '61+']
df['hours_bin'] = pd.cut(
    df['hours-per-week'],
    bins=hour_bins,
    labels=hour_labels
)
gain_bins = [-1, 0, 5000, 15000, df['capital-gain'].max()]
gain_labels = ['0', '1-5K', '5K-15K', '15K+']
df['gain_bin'] = pd.cut(
    df['capital-gain'],
    bins=gain_bins,
    labels=gain_labels
)

grouped_counts = (
    df
    .groupby(['hours_bin', 'gain_bin', 'income'])
    .size()
    .unstack(fill_value=0)
)
grouped_counts['percent_>50K'] = (
    grouped_counts['>50K'] / 
    (grouped_counts['>50K'] + grouped_counts['<=50K'])
) * 100

heat = grouped_counts.reset_index().pivot(
    index='hours_bin',
    columns='gain_bin',
    values='percent_>50K'
).fillna(0)

fig, ax = plt.subplots(figsize=(10,6), facecolor='#d9d9de')
ax.set_facecolor('whitesmoke')

plt.imshow(heat)
plt.colorbar(label='Percentage Earning >50K')

plt.xticks(range(len(heat.columns)), heat.columns)
plt.yticks(range(len(heat.index)), heat.index)

plt.xlabel('Capital Gain Category')
plt.ylabel('Hours Per Week Category')
plt.title('Figure 3 -> Hours Worked & Capital Gain vs Income Percentage that is >50K')
plt.show()
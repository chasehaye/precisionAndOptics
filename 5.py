import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("adult.csv")
df['income'] = df['income'].str.strip()
df = df[(df['workclass'] != '?') & (df['native-country'] != '?')]

top_countries = df['native-country'].value_counts().nlargest(10).index
df = df[df['native-country'].isin(top_countries)]

grouped_counts = (
    df.groupby(['workclass', 'native-country', 'income'])
      .size()
      .unstack(fill_value=0)
)
grouped_counts['percent_>50K'] = (
    grouped_counts['>50K'] / (grouped_counts['>50K'] + grouped_counts['<=50K'])
) * 100
heat = grouped_counts.reset_index().pivot(
    index='workclass',
    columns='native-country',
    values='percent_>50K'
).fillna(0)

fig, ax = plt.subplots(figsize=(10,6), facecolor='#d9d9de')
ax.set_facecolor('whitesmoke')

im = plt.imshow(heat, aspect='auto', cmap='YlOrRd')
plt.xticks(ticks=np.arange(len(heat.columns)), labels=heat.columns, rotation=60, ha='right')
plt.yticks(ticks=np.arange(len(heat.index)), labels=heat.index)
plt.colorbar(im, label='% >50K')
plt.title('Figure 5 -> Workclass + Native Country vs Income Percentage that is >50K')
plt.tight_layout()
plt.show()
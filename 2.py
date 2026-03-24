import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("adult.csv")

df['income'] = df['income'].str.strip()
df = df[df['occupation'] != '?']


grouped_counts = (
    df
    .groupby(['education', 'occupation', 'income'])
    .size()
    .unstack(fill_value=0)
)
grouped_counts['percent_>50K'] = (
    grouped_counts['>50K'] / 
    (grouped_counts['>50K'] + grouped_counts['<=50K'])
) * 100
grouped_counts = grouped_counts.reset_index()

heat = grouped_counts.pivot(index='education',
                   columns='occupation',
                   values='percent_>50K').fillna(0)
edu_order = (
    df[['education', 'education-num']]
    .drop_duplicates()
    .sort_values('education-num')
)['education']
heat = heat.loc[edu_order]

plt.imshow(heat)
plt.colorbar(label='Percentage Earning >50K')

plt.xticks(ticks=np.arange(len(heat.columns)),
           labels=heat.columns,
           rotation=60,
           ha='right')
plt.yticks(ticks=np.arange(len(heat.index)),
           labels=heat.index)

plt.title('Figure 2 -> Education and Occupation vs Income Percentage that is >50K')
plt.xlabel('Occupation')
plt.ylabel('Education Level')
plt.show()
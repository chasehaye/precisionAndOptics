import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("adult.csv")
df['income'] = df['income'].str.strip()

fig, axes = plt.subplots(2, 1, figsize=(10,10), facecolor='#d9d9de')

for ax in axes:
    ax.set_facecolor('whitesmoke')

marital_percentage = (
    df.groupby(['marital-status', 'income'])
      .size()
      .unstack(fill_value=0)
)

marital_percentage['percent_>50K'] = (
    marital_percentage['>50K'] /
    (marital_percentage['>50K'] + marital_percentage['<=50K'])
) * 100

marital_percentage = marital_percentage.sort_values('percent_>50K', ascending=False)

axes[0].bar(marital_percentage.index, marital_percentage['percent_>50K'], color='#B8860B')
axes[0].set_title('Figure 4 -> Income Distribution by Marital Status')
axes[0].set_ylabel('% Earning >50K')
axes[0].tick_params(axis='x', rotation=60)

relationship_pct = (
    df.groupby(['relationship', 'income'])
      .size()
      .unstack(fill_value=0)
)

relationship_pct['percent_>50K'] = (
    relationship_pct['>50K'] /
    (relationship_pct['>50K'] + relationship_pct['<=50K'])
) * 100

relationship_pct = relationship_pct.sort_values('percent_>50K', ascending=False)

axes[1].bar(relationship_pct.index, relationship_pct['percent_>50K'], color='#B8860B')
axes[1].set_title('Figure 4.1 -> Income Distribution by Relationship Role')
axes[1].set_ylabel('% Earning >50K')
axes[1].tick_params(axis='x', rotation=60)

plt.subplots_adjust(hspace=0.7)

plt.show()
from data import df
import matplotlib.pyplot as plt
import seaborn as sns
#4.1

fig, axes = plt.subplots(1, 3, figsize=(20, 6))

sns.histplot(
    data=df,
    x="conversion",
    hue="channel",
    kde=True,
    bins=10,
    alpha=0.6,
    ax=axes[0],
)
axes[0].set_title("Распределение conversion по каналам")
axes[0].set_xlabel("conversion")
axes[0].set_ylabel("Частота")

#4.2

sns.boxplot(
    data=df,
    x="region",
    y="revenue",
    hue="channel",
    ax=axes[1],
)
axes[1].set_title("Boxplot revenue по region и channel")
axes[1].set_xlabel("region")
axes[1].set_ylabel("revenue")
axes[1].tick_params(axis="x", rotation=45)

#4.3

sns.violinplot(
    data=df,
    x="region",
    y="conversion",
    ax=axes[2],
)
axes[2].set_title("Violinplot conversion по region")
axes[2].set_xlabel("region")
axes[2].set_ylabel("conversion")

plt.tight_layout()
plt.show()
plt.close(fig)
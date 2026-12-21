from data import df
import matplotlib.pyplot as plt

#2

fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(18, 5))
axes[0].plot(df["date"], df["revenue"])
axes[0].set_title("Revenue по времени")
axes[0].set_xlabel("Дата")
axes[0].set_ylabel("Выручка")
axes[0].tick_params(axis="x", rotation=45)

axes[1].hist(df["conversion"])
axes[1].set_title("Гистограмма conversion")
axes[1].set_xlabel("Конверсия")
axes[1].set_ylabel("Частота")

axes[2].scatter(df["users"], df["revenue"])
axes[2].set_title("users vs revenue")
axes[2].set_xlabel("users")
axes[2].set_ylabel("revenue")

plt.tight_layout()
plt.show()
plt.close(fig)

#3

plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

fig, ax1 = plt.subplots(figsize=(12, 6))

color1 = "tab:blue"
ax1.plot(
    df["date"],
    df["revenue"],
    color=color1,
    linewidth=2,
    label="Выручка",
)
ax1.set_xlabel("Дата")
ax1.set_ylabel("Выручка", color=color1)
ax1.tick_params(axis="y", labelcolor=color1)
ax1.tick_params(axis="x", rotation=45)

ax2 = ax1.twinx()
color2 = "tab:orange"
ax2.plot(
    df["date"],
    df["users"],
    color=color2,
    linewidth=2,
    linestyle="--",
    label="Пользователи",
)
ax2.set_ylabel("Пользователи", color=color2)
ax2.tick_params(axis="y", labelcolor=color2)

max_idx = df["revenue"].idxmax()
max_date = df.loc[max_idx, "date"]
max_rev = df.loc[max_idx, "revenue"]

ax1.annotate(
    f"Макс. выручка: {max_rev:.2f}",
    xy=(max_date, max_rev),
    xytext=(max_date, max_rev * 1.15),
    arrowprops=dict(arrowstyle="->", color="black", lw=1.5),
    fontsize=11,
    fontweight="bold",
    color="black",
    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8),
)

ax1.set_title("Выручка и пользователи по времени", fontsize=14)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

plt.tight_layout()

fig.savefig("files/revenue_users.png", dpi=150)
fig.savefig("files/revenue_users.svg", dpi=150)

plt.show()
plt.close(fig)
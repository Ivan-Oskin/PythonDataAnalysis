from data import df
import plotly.express as px

#6.1
df_line = df.groupby(["date", "channel"], as_index=False)["revenue"].mean()

fig_line = px.line(
    df_line,
    x="date",
    y="revenue",
    color="channel",
    title="Динамика выручки (revenue) по каналам",
    labels={
        "date": "Дата",
        "revenue": "Выручка",
        "channel": "Канал",
    },
    hover_data={
        "revenue": ":.2f",
        "channel": True,
    },
)
fig_line.update_layout(hovermode="x unified")

fig_line.show()

#6.2

fig_scatter = px.scatter(
    df,
    x="date",
    y="revenue",
    size="users",
    color="region",
    title="Scatter: revenue vs date (размер = users, цвет = region)",
    labels={
        "date": "Дата",
        "revenue": "Выручка",
        "users": "Пользователи",
        "region": "Регион",
    },
    hover_data={
        "conversion": ":.4f",
        "channel": True,
        "users": True,
    },
)

fig_scatter.show()

#6.3

df["week"] = (
    (df["date"] - df["date"].min()).dt.days // 7 + 1
)

fig = px.scatter(
    df,
    x="users",
    y="revenue",
    animation_frame="week",
    animation_group="date",
    color="channel",
    size="conversion",
    size_max=24,
    hover_name="date",
    hover_data={
        "date": "|%d.%m.%Y",
        "region": True,
        "conversion": ":.2%",
        "week": False
    },
    category_orders={
        "channel": ["organic", "ads", "email", "social"]
    },
    range_x=[30, 520],
    range_y=[500, 10500],
    title="Weekly Revenue vs Users",
    labels={
        "users": "Количество пользователей",
        "revenue": "Выручка",
        "channel": "Канал привлечения",
        "conversion": "Конверсия"
    }
)

fig.show()

#6.4

fig.write_html(
    "files/weekly_scatter_plotly.html",
    auto_open=False
)
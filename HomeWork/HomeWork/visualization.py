import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("dataset.csv")

os.makedirs("graphs", exist_ok=True)

sns.set_theme(style="whitegrid")

plt.rcParams["figure.figsize"] = (10, 6)


# Функция оформления и сохранения графика
def save_graph(title, x, y, filename):
    plt.title(title)
    plt.xlabel(x)
    plt.ylabel(y)
    plt.tight_layout()
    plt.savefig(f"graphs/{filename}.png", dpi=300, bbox_inches="tight")
    plt.show()
    plt.close()


# 1. Распределение населения
population = df[df["population"] > 0]

sns.histplot(data=population, x="population", bins=30, log_scale=True)

save_graph("Распределение населения", "Население, чел. (лог. шкала)",
           "Количество стран", "population")


# 2. Выбросы по площади
sns.boxplot(data=df, x="area")

save_graph("Выбросы по площади", "Площадь, км²", "", "area")


# 3. Топ-10 стран по плотности
top_10 = df.nlargest(10, "density")

sns.barplot(data=top_10, x="density", y="country")

save_graph("Топ-10 стран по плотности", "Плотность, чел./км²",
           "Страна", "density")


# 4. Связь площади и населения
positive = df[(df["area"] > 0) & (df["population"] > 0)]

sns.scatterplot(data=positive, x="area", y="population")

plt.xscale("log")
plt.yscale("log")

save_graph("Связь площади и населения", "Площадь, км² (лог. шкала)",
           "Население, чел. (лог. шкала)", "scatter")


# 5. Матрица корреляций
corr = df.corr(method="spearman", numeric_only=True)

sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)

save_graph("Корреляция Спирмена", "", "", "correlation")


# 6. Первая гипотеза
median_area = df["area"].median()

df["size"] = "Крупные"
df.loc[df["area"] <= median_area, "size"] = "Небольшие"

sns.boxplot(data=df, x="size", y="density")

plt.yscale("symlog")

save_graph("Сравнение плотности населения", "Размер страны",
           "Плотность, чел./км² (symlog)", "hypothesis1")


# 7. Вторая гипотеза
count = int(len(df) * 0.1)

top = df.nlargest(count, "population")["population"].sum()
other = df["population"].sum() - top

plt.pie([top, other], labels=["Топ-10% стран", "Остальные страны"],
        autopct="%.2f%%")

save_graph("Распределение населения", "", "", "hypothesis2")


# 8. Группы стран по населению
df["group"] = pd.cut(
    df["population"],
    bins=[-1, 1000000, 10000000, 100000000, float("inf")],
    labels=["До 1 млн", "1–10 млн", "10–100 млн", "Более 100 млн"]
)

print(df["group"].value_counts())

sns.countplot(data=df, x="group")

save_graph("Группы стран по населению", "Население",
           "Количество стран", "groups")
import pandas as pd

# 1. Загрузка данных
df = pd.read_csv("dataset.csv")

# 2. Первичный осмотр данных
print("Первые 5 строк:")
print(df.head())

print("Размер таблицы:")
print(df.shape)

print("Информация о таблице:")
df.info()

# 3. Проверка качества данных
print("Количество пропусков:")
print(df.isna().sum())

print("Процент пропусков:")
print(df.isna().mean() * 100)

print("Количество дубликатов:")
print(df.duplicated().sum())

print("Страны с нулевой площадью:")
print(df[df["area"] == 0]["country"])

print("Страны с нулевым населением:")
print(df[df["population"] == 0]["country"])

# 4. Описательная статистика
print("Описательная статистика:")
print(df.describe().round(2))

print("Среднее население:")
print(df["population"].mean())

print("Медианное население:")
print(df["population"].median())

# 5. Поиск выбросов по площади
Q1 = df["area"].quantile(0.25)
Q3 = df["area"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["area"] < lower) | (df["area"] > upper)]

print("Выбросы по площади:")
print(outliers[["country", "area"]].sort_values("area", ascending=False))

print("Количество выбросов:")
print(len(outliers))

# 6. Топ-10 стран по плотности населения
top_10 = df.nlargest(10, "density")

print("Топ-10 стран по плотности населения:")
print(top_10[["country", "density"]].round(2))

# 7. Корреляция Спирмена
correlation = df["area"].corr(df["population"], method="spearman")

print("Корреляция Спирмена:")
print(round(correlation, 3))

# 8. Матрица корреляций
print("Матрица корреляций:")
print(df.corr(numeric_only=True).round(3))

# 9. Первая гипотеза
median_area = df["area"].median()

small = df[df["area"] <= median_area]
large = df[df["area"] > median_area]

small_density = small["density"].median()
large_density = large["density"].median()

print("Плотность населения небольших стран:")
print(round(small_density, 2))

print("Плотность населения крупных стран:")
print(round(large_density, 2))

if small_density > large_density:
    print("Первая гипотеза подтвердилась")
else:
    print("Первая гипотеза не подтвердилась")

# 10. Вторая гипотеза
count = int(len(df) * 0.1)

top_population = df.nlargest(count, "population")

total_population = df["population"].sum()

share = top_population["population"].sum() / total_population * 100

print("Доля населения в 10% самых населённых стран:")
print(round(share, 2), "%")

if share > 50:
    print("Вторая гипотеза подтвердилась")
else:
    print("Вторая гипотеза не подтвердилась")

# 11. Группировка стран по площади

df["size"] = "Крупные"

df.loc[df["area"] <= median_area, "size"] = "Небольшие"

grouped = df.groupby("size")["density"].agg(["count", "mean", "median"])

print("Статистика плотности населения по группам:")
print(grouped.round(2))


# 12. Таблица сопряжённости

median_population = df["population"].median()

df["population_group"] = "Много населения"

df.loc[df["population"] <= median_population, "population_group"] = "Мало населения"

table = pd.crosstab(df["size"], df["population_group"])

print("Таблица сопряжённости:")
print(table)
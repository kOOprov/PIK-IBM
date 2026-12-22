from datetime import date
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup


# 1. Загружаем страницу со всеми странами одним запросом.
url = "https://www.scrapethissite.com/pages/simple/"
headers = {"User-Agent": "CountriesHomework/1.0"}
response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

# 2. Находим все карточки стран в HTML.
soup = BeautifulSoup(response.content, "lxml")
cards = soup.select("div.country")

if len(cards) < 100:
    raise ValueError(f"Найдено только {len(cards)} карточек. Проверь разметку сайта.")

# 3. Из каждой карточки получаем одну строку будущей таблицы.
rows = []
for card in cards:
    country = card.select_one(".country-name").get_text(strip=True)
    capital = card.select_one(".country-capital").get_text(strip=True)
    population = int(card.select_one(".country-population").get_text(strip=True))
    area = float(card.select_one(".country-area").get_text(strip=True))

    # Плотность измеряется в чел./км². При нулевой площади оставляем пропуск.
    if area > 0:
        density = population / area
    else:
        density = None

    rows.append({
        "country": country,
        "capital": capital,
        "population": population,
        "area": area,
        "density": density,
    })

# 4. Создаём таблицу и добавляем сведения об источнике.
df = pd.DataFrame(rows)
df["source_url"] = url
df["collected_at"] = date.today().isoformat()

# 5. Сохраняем CSV рядом с этим скриптом.
csv_path = Path(__file__).with_name("dataset.csv")
df.to_csv(csv_path, index=False, encoding="utf-8")

# 6. Проверяем, сохранились ли размер таблицы и типы столбцов.
saved = pd.read_csv(csv_path)
if saved.shape != df.shape or not saved.dtypes.equals(df.dtypes):
    raise ValueError("После чтения CSV изменились размер таблицы или типы данных.")

print(saved[["country", "capital", "population", "area", "density"]].head())
print(f"Сохранено записей: {len(saved)}")
print(f"Файл: {csv_path}")
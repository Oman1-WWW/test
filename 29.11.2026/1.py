import requests
from bs4 import BeautifulSoup

url = 'https://ufc.com'
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Ищем сразу все значения с классом c-overlap__stats-value
values = soup.find_all("dd", class_="c-overlap__stats-value")

print("Всего найдено значений:", len(values))
for i, val in enumerate(values):
    print(f"Индекс [{i}]: {val.get_text(strip=True)}")


if len(values) >= 4:
    sig_strikes_landed = values.get_text(strip=True)     # первый элемент (индекс ноль)
    sig_strikes_attempted = values.get_text(strip=True)  # второй элемент (индекс один)
    takedowns_landed = values.get_text(strip=True)       # третий элемент (индекс два)
    takedowns_attempted = values.get_text(strip=True)    # четвертый элемент (индекс три)

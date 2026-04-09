import requests
from bs4 import BeautifulSoup

url = "https://westlandtattoo.com.ua/korotki-cytaty-ukrainskoiu/"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Знайдемо всі абзаци (там зазвичай цитати)
    quotes = soup.find_all("p")

    # Відфільтруємо нормальні цитати (не пусті)
    clean_quotes = [q.text.strip() for q in quotes if len(q.text.strip()) > 20]

    input("Натисни Enter щоб отримати першу цитату...")

    if clean_quotes:
        print("\nПерша цитата:")
        print(clean_quotes[0])
    else:
        print("Цитати не знайдені")
else:
    print("Помилка запиту:", response.status_code)

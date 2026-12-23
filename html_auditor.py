import requests
from bs4 import BeautifulSoup

url = input("Введи URL (с https://): ")

try:
    r = requests.get(url, timeout=5)
    soup = BeautifulSoup(r.text, 'html.parser')

    print(f"Статус: {r.status_code}")
    print(f"Title: {soup.title.string if soup.title else 'нет'}")

    forms = soup.find_all('form')
    print(f"Форм на странице: {len(forms)}")
    for f in forms:
        action = f.get('action', 'нет')
        method = f.get('method', 'GET')
        print(f"  Форма: action={action}, method={method}")

    comments = soup.find_all(string=lambda text: isinstance(text, str) and '<!--' in text)
    print(f"Комментариев: {len(comments)}")

    links = soup.find_all('a', href=True)
    print(f"Ссылок: {len(links)}")
    for l in links[:5]:
        print(f"  {l['href']}")
except Exception as e:
    print(f"Ошибка: {e}")

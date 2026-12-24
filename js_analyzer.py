import requests
import re
from bs4 import BeautifulSoup

url = input("Введи URL (с https://): ")

try:
    r = requests.get(url, timeout=5)
    soup = BeautifulSoup(r.text, 'html.parser')

    # Находим все JS-файлы
    scripts = soup.find_all('script', src=True)
    print(f"JS-файлов найдено: {len(scripts)}")

    # Ключевые слова для поиска
    patterns = {
        "API-ключи": r"(api[_-]?key|apikey|secret|token)[\"']?\s*[:=]\s*[\"']([a-zA-Z0-9_\-]{16,})[\"']",
        "Эндпоинты": r"[\"'](/api/[a-zA-Z0-9_\-/]+)[\"']",
        "Комментарии": r"//.*(password|secret|key|admin).*",
    }

    for s in scripts[:5]:  # первые 5 JS-файлов
        js_url = s['src']
        if not js_url.startswith('http'):
            js_url = url.rstrip('/') + '/' + js_url.lstrip('/')

        try:
            js = requests.get(js_url, timeout=5).text
            print(f"\n=== {js_url} ===")
            for name, pattern in patterns.items():
                matches = re.findall(pattern, js, re.IGNORECASE)
                if matches:
                    print(f"[!] {name}: {matches[:3]}")
        except:
            pass
except Exception as e:
    print(f"Ошибка: {e}")

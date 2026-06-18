import requests

# API
WEATHER_API_KEY = "423e5fc05d43e9572bc00e3207c82815"
NEWS_API_KEY = "423e5fc05d43e9572bc00e3207c82815"

# URL
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city="Moscow"):
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric",
        "lang": "ru"
    }

    try:
        # get
        response = requests.get(WEATHER_URL, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()

        result = {
            "city": data.get("name", "Неизвестно"),
            "temperature": data.get("main", {}).get("temp", "Н/Д"),
            "description": data.get("weather", [{}])[0].get("description", "Н/Д").capitalize(),
            "humidity": data.get("main", {}).get("humidity", "Н/Д"),
            "wind_speed": data.get("wind", {}).get("speed", "Н/Д"),
        }
        return result

    except requests.exceptions.Timeout:
        print("Превышено время ожидания ответа (таймаут 5 сек).")
    except requests.exceptions.HTTPError as http_err:
        status = response.status_code
        if status == 401:
            print("Ошибка 401: неверный API-ключ.")
        elif status == 404:
            print(f"Ошибка 404: город '{city}' не найден.")
        else:
            print(f"HTTP-ошибка: {http_err}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
    except (KeyError, IndexError, ValueError) as parse_err:
        print(f"Ошибка парсинга ответа: {parse_err}")

    return None


def news(query="python", language="en", page_size=10):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "language": language,
        "sortBy": "publishedAt",
        "pageSize": page_size,
        "apiKey": NEWS_API_KEY,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("status") != "ok":
            print(f"Ошибка API: {data.get('message', 'Неизвестная ошибка')}")
            return None
        return data.get("articles", [])
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        return None


def main():
    weather = get_weather("Moscow")
    if weather:
        print(f"Город:        {weather['city']}")
        print(f"Температура:  {weather['temperature']} °C")
        print(f"Погода:       {weather['description']}")
        print(f"Влажность:    {weather['humidity']} %")
        print(f"Ветер:        {weather['wind_speed']} м/с")
    else:
        print("Не удалось получить данные о погоде.")

    articles = news(query="python", language="en", page_size=10)
    if not articles:
        print("Новости не найдены или произошла непредвиденная ошибка.")
        return

    print(f"Найдено статей: {len(articles)}\n")

    for i, article in enumerate(articles, start=1):
        title = article.get("title", "Без заголовка")
        description = article.get("description", "Описание отсутствует") or ""
        url = article.get("url", "#")
        published = article.get("publishedAt", "Дата неизвестна")

        print(f"{i}. {title}")
        print(f"   Дата: {published[:10]}")
        print(f"   Описание: {description[:120]}{'...' if len(description) > 120 else ''}")
        print(f"   Ссылка: {url}\n")


if __name__ == "__main__":
    main()
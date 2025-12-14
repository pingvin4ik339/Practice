import requests
from bs4 import BeautifulSoup

def get_currency_rates(show_all=False, currency_code=None):
    """
    Получает курсы валют с сайта ЦБ РФ
    
    Args:
        show_all: Показать все валюты (True) или только основные (False)
        currency_code: Код конкретной валюты (например, 'USD')
    
    Returns:
        Список словарей с курсами валют
    """
    url = "https://www.cbr.ru/currency_base/daily/"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table', class_='data')
        
        if not table:
            print("❌ Таблица с курсами не найдена.")
            return []
        
        rows = table.find_all('tr')[1:]
        results = []
        
        # Основные валюты для фильтрации
        main_currencies = ['USD', 'EUR', 'GBP', 'CNY', 'JPY', 'CHF', 'CAD', 'AUD']
        
        for row in rows:
            cols = row.find_all('td')
            if len(cols) >= 5:
                code = cols[1].text.strip()
                name = cols[3].text.strip()
                rate = cols[4].text.strip()
                
                # Фильтрация по коду валюты
                if currency_code and code != currency_code.upper():
                    continue
                
                # Фильтрация только основных валют
                if not show_all and code not in main_currencies:
                    continue
                
                currency_data = {
                    'code': code,
                    'name': name,
                    'rate': rate
                }
                results.append(currency_data)
        
        return results
    
    except requests.RequestException as e:
        print(f"❌ Ошибка при получении данных: {e}")
        return []

def display_currency_rates(rates):
    """Отображает курсы валют в читаемом формате"""
    if not rates:
        print("❌ Данные о курсах валют не получены.")
        return
    
    print("\n📊 Курсы валют ЦБ РФ (на сегодня):")
    print("=" * 50)
    
    for currency in rates:
        print(f"{currency['code']:>4} ({currency['name']:30}): {currency['rate']:>10} RUB")
    
    print("=" * 50)
    print(f"Всего валют: {len(rates)}")

def main():
    """Основная функция для запуска парсера"""
    rates = get_currency_rates(show_all=False)
    display_currency_rates(rates)

if __name__ == "__main__":
    main()
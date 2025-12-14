import csv
import sys
import os
import re

def extract_column_data(input_file=None, keyword=None, output_file=None):
    """
    Извлекает данные из CSV по ключевому слову в названии столбца
    """
    if not input_file:
        input_file = input("CSV файл: ").strip()
    
    if not keyword:
        keyword = input("Ключевое слово для поиска столбца: ").strip()
    
    if not output_file:
        output_file = f"{keyword}_data.csv"
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
            f.seek(0)
            
            # Определяем разделитель
            dialect = csv.Sniffer().sniff(content[:1024])
            delimiter = dialect.delimiter
            
            # Читаем данные
            reader = csv.reader(f, delimiter=delimiter)
            headers = next(reader)
            
            # Ищем столбец по ключевому слову
            matching_columns = []
            for i, header in enumerate(headers):
                if keyword.lower() in header.lower():
                    matching_columns.append((i, header))
            
            if not matching_columns:
                print(f"❌ Столбцы, содержащие '{keyword}', не найдены.")
                print(f"   Доступные столбцы: {', '.join(headers)}")
                return
            
            # Выбор столбца если их несколько
            column_index, column_name = matching_columns[0]
            if len(matching_columns) > 1:
                print(f"\n🔍 Найдено несколько столбцов:")
                for idx, (i, name) in enumerate(matching_columns, 1):
                    print(f"   {idx}. {name}")
                
                try:
                    choice = int(input(f"Выберите номер столбца (1-{len(matching_columns)}): "))
                    if 1 <= choice <= len(matching_columns):
                        column_index, column_name = matching_columns[choice-1]
                    else:
                        print(f"   Используется первый столбец: {column_name}")
                except:
                    print(f"   Используется первый столбец: {column_name}")
            
            print(f"📥 Извлекаем данные из столбца: '{column_name}'")
            
            # Извлекаем данные
            data = []
            for row_num, row in enumerate(reader, 2):
                if column_index < len(row):
                    value = row[column_index].strip()
                    if value:
                        data.append(value)
            
        # Сохраняем в файл
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([column_name])
            for item in data:
                writer.writerow([item])
        
        print(f"\n✅ Успешно извлечено {len(data)} записей")
        print(f"💾 Результат сохранен в файл: {output_file}")
        
        # Предпросмотр данных
        if data and input("\nПоказать первые 5 записей? (y/n): ").lower() == 'y':
            print("\nПервые 5 записей:")
            for i, item in enumerate(data[:5], 1):
                print(f"  {i}. {item}")
            if len(data) > 5:
                print(f"  ... и еще {len(data) - 5} записей")
                
    except FileNotFoundError:
        print(f"❌ Файл '{input_file}' не найден.")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def find_pattern_in_file():
    """Поиск паттернов в текстовом файле"""
    file_path = input("Текстовый файл: ").strip()
    pattern = input("Регулярное выражение для поиска: ").strip()
    output_file = input("Выходной файл (по умолчанию matches.txt): ").strip() or "matches.txt"
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        matches = re.findall(pattern, content)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Найдено совпадений: {len(matches)}\n")
            f.write("=" * 50 + "\n\n")
            for i, match in enumerate(matches, 1):
                f.write(f"{i}. {match}\n")
        
        print(f"\n✅ Найдено {len(matches)} совпадений")
        print(f"💾 Результат сохранен в: {output_file}")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def main_menu():
    """Меню обработки текстовых данных"""
    while True:
        print("\n" + "=" * 50)
        print("📄 ОБРАБОТКА ТЕКСТОВЫХ ДАННЫХ")
        print("=" * 50)
        print("1. Извлечь данные из CSV по ключевому слову")
        print("2. Найти паттерн в текстовом файле")
        print("3. Назад")
        print("=" * 50)
        
        choice = input("Выберите действие (1-3): ").strip()
        
        if choice == '1':
            extract_column_data()
        elif choice == '2':
            find_pattern_in_file()
        elif choice == '3':
            break
        else:
            print("❌ Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main_menu()
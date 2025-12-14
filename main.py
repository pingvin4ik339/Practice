import os
import sys

# Добавляем scripts в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))

from scripts import backup, parser, file_organizer, text_processor

def clear_screen():
    """Очищает экран консоли"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Выводит заголовок программы"""
    clear_screen()
    print("╔══════════════════════════════════════════════════════╗")
    print("║             МНОГОФУНКЦИОНАЛЬНЫЕ УТИЛИТЫ              ║")
    print("║              АВТОМАТИЗАЦИЯ И ОБРАБОТКА               ║")
    print("╚══════════════════════════════════════════════════════╝")
    print()

def backup_menu():
    """Меню резервного копирования"""
    while True:
        print("\n" + "=" * 50)
        print("РЕЗЕРВНОЕ КОПИРОВАНИЕ")
        print("=" * 50)
        print("1. Создать бэкап текущей папки")
        print("2. Создать бэкап указанной папки")
        print("3. Назад")
        print("=" * 50)
        
        choice = input("Выберите действие (1-3): ").strip()
        
        if choice == '1':
            print("\nСоздаю бэкап текущей папки...")
            backup.create_backup()
            input("\nНажмите Enter для продолжения...")
        elif choice == '2':
            folder = input("Введите путь к папке: ").strip()
            if os.path.exists(folder):
                print(f"\nСоздаю бэкап папки: {folder}")
                backup.create_backup(folder)
            else:
                print(f"Папка '{folder}' не существует.")
            input("\nНажмите Enter для продолжения...")
        elif choice == '3':
            break
        else:
            print("Неверный выбор.")
    
    # Показать лог
    log_file = 'backup.log'
    if os.path.exists(log_file):
        print(f"\nПоследние записи из лога:")
        with open(log_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()[-5:]  # Последние 5 строк
            for line in lines:
                print(f"  {line.strip()}")
    
    input("\nНажмите Enter для продолжения...")

def parser_menu():
    """Меню парсера валют"""
    while True:
        print("\n" + "=" * 50)
        print("ПАРСЕР КУРСОВ ВАЛЮТ")
        print("=" * 50)
        print("1. Показать все валюты")
        print("2. Назад")
        print("=" * 50)
        
        choice = input("Выберите действие (1-5): ").strip()
        

        if choice == '1':
            print("\nПолучаю все курсы валют...")
            rates = parser.get_currency_rates(show_all=True)
            parser.display_currency_rates(rates)
            input("\nНажмите Enter для продолжения...")
        elif choice == '2':
            break
        else:
            print("Неверный выбор.")

def organizer_menu():
    """Меню организации файлов"""
    while True:
        print("\n" + "=" * 50)
        print("ОРГАНИЗАТОР ФАЙЛОВ")
        print("=" * 50)
        print("1. Организовать файлы в текущей папке")
        print("2. Организовать файлы в указанной папке")
        print("3. Назад")
        print("=" * 50)
        
        choice = input("Выберите действие (1-4): ").strip()
        
        if choice == '1':
            print("\nОрганизую файлы в текущей папке...")
            file_organizer.organize_files(os.getcwd())
            input("\nНажмите Enter для продолжения...")
        elif choice == '2':
            folder = input("Введите путь к папке: ").strip()
            if os.path.exists(folder):
                file_organizer.organize_files(folder)
            else:
                print(f"Папка '{folder}' не существует.")
            input("\nНажмите Enter для продолжения...")
        elif choice == '3':
            break
        else:
            print("Неверный выбор.")

def main():
    """Главное меню программы"""
    while True:
        print_header()
        print("Выберите модуль для работы:")
        print("1. Резервное копирование")
        print("2. Парсер курсов валют")
        print("3. Организатор файлов")
        print("4. Обработка текстовых данных")
        print("0. Выход")
        print("-" * 50)
        
        choice = input("Ваш выбор (0-5): ").strip()
        
        if choice == '1':
            backup_menu()
        elif choice == '2':
            parser_menu()
        elif choice == '3':
            organizer_menu()
        elif choice == '4':
            text_processor.main_menu()
        elif choice == '0':
            sys.exit(0)
        else:
            print("Неверный выбор. Попробуйте снова.")
            input("Нажмите Enter для продолжения...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n Программа завершена пользователем.")
        sys.exit(0)
    except Exception as e:
        print(f"\nКритическая ошибка: {e}")
        sys.exit(1)
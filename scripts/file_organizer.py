import os
import shutil
from pathlib import Path

extensions = {
    'Изображения': ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'svg', 'webp', 'tiff', 'ico'],
    'Документы': ['pdf', 'doc', 'docx', 'txt', 'rtf', 'xls', 'xlsx', 'ppt', 'pptx', 'odt', 'ods'],
    'Архивы': ['zip', 'rar', '7z', 'tar', 'gz', 'bz2', 'xz'],
    'Видео': ['mp4', 'avi', 'mkv', 'mov', 'wmv', 'flv', 'webm', 'm4v'],
    'Аудио': ['mp3', 'wav', 'flac', 'aac', 'ogg', 'm4a', 'wma'],
    'Программы': ['exe', 'msi', 'dmg', 'pkg', 'deb', 'rpm', 'apk'],
    'Торренты': ['torrent'],
    'Код': ['py', 'js', 'html', 'css', 'java', 'cpp', 'c', 'json', 'xml', 'php', 'rb'],
    'Другое': []
}

def organize_files(folder_path=None, create_folders=True):
    """
    Организует файлы по категориям
    
    Args:
        folder_path: Путь к папке для организации
        create_folders: Создавать ли папки категорий
    """
    if folder_path is None:
        folder_path = input("Введите путь к папке для организации: ").strip()
    
    folder_path = Path(folder_path)
    
    if not folder_path.exists():
        print(f"❌ Папка '{folder_path}' не существует.")
        return
    
    # Создание папок категорий
    if create_folders:
        for category in extensions.keys():
            category_path = folder_path / category
            if not category_path.exists():
                category_path.mkdir()
                print(f"📁 Создана папка: {category}")
    
    # Обратный словарь для быстрого поиска
    ext_to_category = {}
    for category, exts in extensions.items():
        for ext in exts:
            ext_to_category[ext.lower()] = category
    
    # Обработка файлов
    files_processed = 0
    files_moved = 0
    
    for item in folder_path.iterdir():
        if item.is_file():
            files_processed += 1
            extension = item.suffix[1:].lower() if item.suffix else ''
            
            # Определяем категорию
            category = ext_to_category.get(extension, 'Другое')
            
            if category != 'Другое' or (category == 'Другое' and extension):
                target_path = folder_path / category / item.name
                
                # Обработка дубликатов
                counter = 1
                while target_path.exists():
                    name_parts = item.stem, item.suffix
                    new_name = f"{name_parts[0]}_{counter}{name_parts[1]}"
                    target_path = folder_path / category / new_name
                    counter += 1
                
                try:
                    shutil.move(str(item), str(target_path))
                    files_moved += 1
                    print(f"➡️  Перемещен: {item.name} -> {category}")
                except Exception as e:
                    print(f"❌ Ошибка при перемещении {item.name}: {e}")
    
    # Удаление пустых папок
    removed_count = 0
    for item in folder_path.iterdir():
        if item.is_dir() and item.name not in extensions.keys():
            try:
                if not any(item.iterdir()):
                    item.rmdir()
                    removed_count += 1
                    print(f"🗑️  Удалена пустая папка: {item.name}")
            except Exception as e:
                print(f"⚠️  Не удалось удалить папку {item.name}: {e}")
    
    # Статистика
    print(f"\n📊 Статистика:")
    print(f"   Обработано файлов: {files_processed}")
    print(f"   Перемещено файлов: {files_moved}")
    print(f"   Удалено пустых папок: {removed_count}")
    print(f"   Файлы в 'Другое': {files_processed - files_moved}")

if __name__ == "__main__":
    organize_files()
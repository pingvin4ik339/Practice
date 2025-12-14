import os
import zipfile
import datetime
import logging

def setup_backup_logging():
    """Настройка логирования для модуля бэкапа"""
    logging.basicConfig(
        filename='backup.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        encoding='utf-8'
    )

def create_backup(source_folder=None, backup_folder_name='backups'):
    """
    Создает резервную копию папки
    
    Args:
        source_folder: Путь к папке для резервного копирования
        backup_folder_name: Имя папки для хранения бэкапов
    """
    try:
        setup_backup_logging()
        
        # Если папка не указана, используем папку скрипта
        if source_folder is None:
            source_folder = os.path.dirname(os.path.abspath(__file__))
        
        # Папка для бэкапов
        backup_folder = os.path.join(source_folder, backup_folder_name)
        
        # Создаем папку для бэкапов, если она не существует
        if not os.path.exists(backup_folder):
            os.makedirs(backup_folder)
            logging.info(f'Создана папка для бэкапов: {backup_folder}')
        
        # Получаем текущую дату
        date_str = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        
        # Формируем имя архива
        archive_name = f'backup_{date_str}.zip'
        archive_path = os.path.join(backup_folder, archive_name)
        
        # Логируем начало процесса
        logging.info(f'Начинаем резервное копирование из {source_folder} в {archive_path}')
        
        # Создаем ZIP-архив
        with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(source_folder):
                # Исключаем папку backups из копирования
                if backup_folder_name in dirs:
                    dirs.remove(backup_folder_name)
                
                for file in files:
                    file_path = os.path.join(root, file)
                    # Не бэкапим логи бэкапов
                    if not file.endswith('backup.log'):
                        arcname = os.path.relpath(file_path, source_folder)
                        zipf.write(file_path, arcname)
        
        logging.info(f'Резервное копирование завершено успешно. Архив: {archive_path}')
        print(f"✅ Бэкап создан: {archive_path}")
        return archive_path
    
    except Exception as e:
        logging.error(f'Ошибка при создании резервной копии: {str(e)}')
        print(f"❌ Ошибка: {str(e)}")
        return None

if __name__ == '__main__':
    create_backup()
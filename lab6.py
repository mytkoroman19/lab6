import logging
import os

class FileNotFound(OSError):
    """Файл не знайдено"""
    pass

class FileCorrupted(OSError):
    """Файл пошкоджено або неможливо прочитати/записати"""
    pass

def logged(exception_type, mode="file"):
    """
    Декоратор, який перехоплює заданий exception_type та логує його.
    mode = "console" → лог у консоль
    mode = "file" → лог у файл log.txt
    """

    
    logger = logging.getLogger("file_logger")
    logger.setLevel(logging.ERROR)

    
    if logger.hasHandlers():
        logger.handlers.clear()

    if mode == "console":
        handler = logging.StreamHandler()
    elif mode == "file":
        handler = logging.FileHandler("log.txt", encoding="utf-8")
    else:
        raise ValueError("Невідомий режим логування")

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exception_type as e:
                logger.error(f"Помилка: {str(e)}")
                raise
        return wrapper
    return decorator

 
class TextFileHandler:

    def __init__(self, path):
        """Перевірка існування файлу"""
        self.path = path

        if not os.path.exists(path):
            raise FileNotFound(f"Файл '{path}' не знайдено")

    @logged(FileCorrupted, mode="console")
    def read(self):
        """Читання текстового файлу"""
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception:
            raise FileCorrupted("Неможливо прочитати файл")

    @logged(FileCorrupted, mode="file")
    def write(self, data):
        """Перезапис файлу"""
        try:
            with open(self.path, "w", encoding="utf-8") as f:
                f.write(data)
        except Exception:
            raise FileCorrupted("Неможливо записати у файл")

    @logged(FileCorrupted, mode="file")
    def append(self, data):
        """Дописування в кінець файлу"""
        try:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(data)
        except Exception:
            raise FileCorrupted("Неможливо дописати у файл")
        

 
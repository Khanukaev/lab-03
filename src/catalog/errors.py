class CatalogError(Exception):
    pass


class InvalidClassroomError(CatalogError):
    def __init__(self):
        super().__init__("Некорректные данные аудитории")


class NotFoundClassroomError(CatalogError):
    def __init__(self):
        super().__init__("Аудитория с указанным ID не найдена")


class WrongFormatError(CatalogError):
    def __init__(self):
        super().__init__("Версия формата файла каталога не поддерживается")


class DuplicateIdError(CatalogError):
    def __init__(self, classroom_id):
        super().__init__(f"Аудитория с ID {classroom_id} уже существует")


class CorruptedFileError(CatalogError):
    def __init__(self):
        super().__init__("Файл каталога повреждён или содержит некорректные данные")

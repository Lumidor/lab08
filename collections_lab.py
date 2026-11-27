"""Лабораторная работа: коллекции Python (list, dict, set, tuple).

Вариант 1: предметная область — учебные занятия, поле amount — часы.
"""

PUNCTUATION = ".,!?;:"

# Общий набор для проверки.
SAMPLE_RECORDS = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]

# Индивидуальный вариант 1
RECORDS = [
    {"title": "Введение в Python", "category": "лекция", "amount": 2},
    {"title": "Списки и словари", "category": "лекция", "amount": 3},
    {"title": "Циклы и функции", "category": "практика", "amount": 4},
    {"title": "Работа с множествами", "category": "практика", "amount": 2},
    {"title": "Разбор ошибок", "category": "семинар", "amount": 1},
    {"title": "Работа с файлами", "category": "лекция", "amount": 2},
]


#Задание 1. Частоты слов

def word_counts(text):
    """Возвращает словарь «слово -> количество».

    Нижний регистр, разбиение по пробельным символам, удаление
    знаков .,!?;: с краёв слова, пустые результаты пропускаются.
    """
    counts = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(PUNCTUATION)
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def print_word_counts(counts):
    """Выводит пары «слово: количество» по алфавиту."""
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


#Задание 2. Учебные интересы

def common_topics(first, second):
    """Отсортированный список тем, которые есть в обоих списках."""
    return sorted(set(first) & set(second))


def all_topics(first, second):
    """Отсортированный список всех уникальных тем из двух списков."""
    return sorted(set(first) | set(second))


#Задание 3. Запись и пара

def record_and_pair_demo():
    """Демонстрация словаря-записи и кортежа-пары."""
    record = {"title": "Python", "hours": 4}
    record["hours"] = 6            
    record["completed"] = False    

    pair = (record["title"], record["hours"])
    title, hours = pair            
    print(f"Запись: {record}")
    print(f"Пара: {title}, {hours}")
    return record, pair


#Индивидуальный вариант

def totals_by_category(records):
    """Словарь сумм amount по категориям. Входные данные не изменяются."""
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    """Названия записей категории в исходном порядке. Неизвестная категория -> []."""
    return [record["title"] for record in records if record["category"] == category]


def print_summary(records):
    """Сводка по категориям в алфавитном порядке."""
    totals = totals_by_category(records)
    for category in sorted(totals):
        print(f"{category}: {totals[category]} ч")


def main():
    print("== Задание 1. Частоты слов ==")
    print_word_counts(word_counts("Python, python! SQL; sql? Python:"))

    print("\n== Задание 2. Учебные интересы ==")
    mine = ["python", "sql", "python"]
    friend = ["sql", "git"]
    print("Общие:", common_topics(mine, friend))
    print("Все:", all_topics(mine, friend))

    print("\n== Задание 3. Запись и пара ==")
    record_and_pair_demo()

    print("\n== Индивидуальный вариант 1: учебные занятия ==")
    print("Сводка по категориям (часы):")
    print_summary(RECORDS)
    category = input("\nВведите категорию для поиска: ").strip()
    print(f"Занятия категории «{category}»: {titles_in_category(RECORDS, category)}")


if __name__ == "__main__":
    main()

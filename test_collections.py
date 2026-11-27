from collections_lab import (
    RECORDS,
    SAMPLE_RECORDS,
    all_topics,
    common_topics,
    record_and_pair_demo,
    titles_in_category,
    totals_by_category,
    word_counts,
)


def test_word_counts():
    assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
    assert word_counts("!!!") == {}
    assert word_counts("") == {}


def test_topics():
    first = ["python", "sql", "python"]
    second = ["sql", "git"]
    assert common_topics(first, second) == ["sql"]
    assert all_topics(first, second) == ["git", "python", "sql"]


def test_topics_with_empty_list():
    assert common_topics([], ["sql", "git"]) == []
    assert all_topics([], ["sql", "git", "sql"]) == ["git", "sql"]
    assert common_topics(["python"], []) == []
    assert all_topics(["python", "python"], []) == ["python"]


def test_record_and_pair():
    record, pair = record_and_pair_demo()
    assert record == {"title": "Python", "hours": 6, "completed": False}
    assert pair == ("Python", 6)


def test_totals_by_category():
    assert totals_by_category(SAMPLE_RECORDS) == {"основное": 7, "дополнительное": 2}
    assert totals_by_category([]) == {}


def test_titles_in_category():
    assert titles_in_category(SAMPLE_RECORDS, "основное") == ["A", "C"]
    assert titles_in_category(SAMPLE_RECORDS, "нет") == []


def test_records_not_modified():
    before = [record.copy() for record in SAMPLE_RECORDS]
    totals_by_category(SAMPLE_RECORDS)
    titles_in_category(SAMPLE_RECORDS, "основное")
    assert SAMPLE_RECORDS == before


def test_individual_variant_data():
    assert len(RECORDS) >= 5
    categories = [record["category"] for record in RECORDS]
    assert len(set(categories)) == 3
    assert len(categories) > len(set(categories))  
    assert totals_by_category(RECORDS) == {"лекция": 7, "практика": 6, "семинар": 1}
    assert titles_in_category(RECORDS, "лекция") == [
        "Введение в Python",
        "Списки и словари",
        "Работа с файлами",
    ]


if __name__ == "__main__":
    tests = [(name, obj) for name, obj in sorted(globals().items())
             if name.startswith("test_") and callable(obj)]
    for name, func in tests:
        func()
        print(f"OK  {name}")
    print(f"Все проверки пройдены: {len(tests)}")

"""
build_knowledge_base.py

Создаёт базу знаний для RAG-бота:
1. Содержит 32 исходных документа по вселенной Star Wars (характеры, планеты, технологии).
2. Применяет словарь замен terms_map.json — заменяет все термины на вымышленные.
3. Сохраняет результат в knowledge_base/ (готовые .md документы).

Логика замены:
- термины сортируются по длине (длинные раньше коротких), чтобы "Darth Vader"
  заменился целиком до того как сработает отдельное слово;
- замена по границам слова (\\b) и регистронезависимая;
- сохраняется регистр первой буквы.
"""

import json
import re
import os

SOURCE_DIR = "source_raw"
OUTPUT_DIR = "knowledge_base"
TERMS_FILE = "terms_map.json"


def load_flat_terms(path):
    """Загружает terms_map.json и собирает плоский словарь термин->замена."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    flat = {}
    for category, mapping in data.items():
        if category.startswith("_"):
            continue
        flat.update(mapping)
    # Сортируем по длине ключа убыванию — длинные термины заменяются первыми
    return dict(sorted(flat.items(), key=lambda kv: len(kv[0]), reverse=True))


def replace_terms(text, terms):
    """Заменяет все термины в тексте на вымышленные, сохраняя регистр первой буквы."""
    for original, replacement in terms.items():
        # Многословные термины могут быть разбиты переносом строки —
        # разрешаем любой пробельный символ между словами термина
        escaped = r"\s+".join(re.escape(word) for word in original.split())
        pattern = re.compile(r"\b" + escaped + r"\b", re.IGNORECASE)

        def _sub(match):
            found = match.group(0)
            # Сохраняем регистр первой буквы
            if found[0].isupper():
                return replacement[0].upper() + replacement[1:]
            return replacement[0].lower() + replacement[1:]

        text = pattern.sub(_sub, text)
    return text


def main():
    terms = load_flat_terms(TERMS_FILE)
    print(f"Загружено терминов для замены: {len(terms)}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    files = sorted(f for f in os.listdir(SOURCE_DIR) if f.endswith(".md"))
    print(f"Найдено исходных документов: {len(files)}")

    for fname in files:
        with open(os.path.join(SOURCE_DIR, fname), encoding="utf-8") as f:
            text = f.read()
        replaced = replace_terms(text, terms)
        with open(os.path.join(OUTPUT_DIR, fname), "w", encoding="utf-8") as f:
            f.write(replaced)

    print(f"Готово. Обработано и сохранено в {OUTPUT_DIR}/: {len(files)} документов")


if __name__ == "__main__":
    main()

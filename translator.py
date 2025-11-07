import asyncio
from googletrans import Translator, LANGUAGES


async def TransLate(text: str, lang: str) -> str:
    lang = lang.lower()

    if lang in LANGUAGES:
        lang_code = lang
    else:
        lang_code = None
        for code, name in LANGUAGES.items():
            if name.lower() == lang:
                lang_code = code
                break

    if not lang_code:
        return f"Помилка: невідома мова '{lang}'"

    async with Translator() as translator:
        result = await translator.translate(text, dest=lang_code)
    return result.text


async def LangDetect(text: str):
    async with Translator() as translator:
        info = await translator.detect(text)
    return info


def CodeLang(lang: str) -> str:
    lang = lang.lower()

    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()

    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code

    return f"Помилка: мова '{lang}' не знайдена!"


def main():
    print("=" * 50)
    print("Програма перекладу тексту")
    print("=" * 50)

    while True:
        print("\nМеню:")
        print("1. Перекласти текст")
        print("2. Визначити мову тексту")
        print("3. Конвертувати код/назву мови")
        print("4. Вийти")

        choice = input("\nВиберіть опцію (1-4): ").strip()

        if choice == "1":
            text = input("\nВведіть текст для перекладу: ").strip()
            if not text:
                print("Помилка: текст не може бути порожнім")
                continue

            lang = input("Введіть мову перекладу (назва або код, наприклад 'english' або 'en'): ").strip()
            if not lang:
                print("Помилка: мова не може бути порожньою")
                continue

            result = asyncio.run(TransLate(text, lang))
            print(f"\nРезультат перекладу: {result}")

        elif choice == "2":
            text = input("\nВведіть текст для визначення мови: ").strip()
            if not text:
                print("Помилка: текст не може бути порожнім")
                continue

            result = asyncio.run(LangDetect(text))
            lang_name = LANGUAGES.get(result.lang, "Невідома")
            print(f"\nМова: {lang_name} ({result.lang})")
            print(f"Точність визначення: {result.confidence}")

        elif choice == "3":
            lang = input("\nВведіть код або назву мови: ").strip()
            if not lang:
                print("Помилка: мова не може бути порожньою")
                continue

            result = CodeLang(lang)
            if lang.lower() in LANGUAGES:
                print(f"\nКод '{lang}' відповідає мові: {result}")
            elif any(name.lower() == lang.lower() for name in LANGUAGES.values()):
                print(f"\nМова '{lang}' має код: {result}")
            else:
                print(f"\n{result}")

        elif choice == "4":
            print("\nДо побачення!")
            break

        else:
            print("\nНевірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()

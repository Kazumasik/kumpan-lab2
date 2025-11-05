from googletrans import Translator, LANGUAGES

translator = Translator()


def TransLate(text: str, lang: str) -> str:
    try:
        lang_lower = lang.lower()
        lang_code = None

        if lang_lower in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang_lower:
                    lang_code = code
                    break
        elif lang_lower in LANGUAGES:
            lang_code = lang_lower
        else:
            return f"Помилка: невідома мова '{lang}'"

        translation = translator.translate(text, dest=lang_code)
        return translation.text

    except Exception as e:
        return f"Помилка перекладу: {str(e)}"


def LangDetect(text: str) -> str:
    try:
        detection = translator.detect(text)
        lang_name = LANGUAGES.get(detection.lang, "Невідома")
        return f"Мова: {lang_name} ({detection.lang}), Confidence: {detection.confidence}"

    except Exception as e:
        return f"Помилка визначення мови: {str(e)}"


def CodeLang(lang: str) -> str:
    try:
        lang_lower = lang.lower()

        if lang_lower in LANGUAGES:
            return f"Код '{lang}' відповідає мові: {LANGUAGES[lang_lower]}"

        for code, name in LANGUAGES.items():
            if name == lang_lower:
                return f"Мова '{lang}' має код: {code}"

        return f"Помилка: невідома мова або код '{lang}'"

    except Exception as e:
        return f"Помилка: {str(e)}"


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

            result = TransLate(text, lang)
            print(f"\nРезультат перекладу: {result}")

        elif choice == "2":
            text = input("\nВведіть текст для визначення мови: ").strip()
            if not text:
                print("Помилка: текст не може бути порожнім")
                continue

            result = LangDetect(text)
            print(f"\n{result}")

        elif choice == "3":
            lang = input("\nВведіть код або назву мови: ").strip()
            if not lang:
                print("Помилка: мова не може бути порожньою")
                continue

            result = CodeLang(lang)
            print(f"\n{result}")

        elif choice == "4":
            print("\nДо побачення!")
            break

        else:
            print("\nНевірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()

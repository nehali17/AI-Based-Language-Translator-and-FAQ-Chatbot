from deep_translator import GoogleTranslator

text = input("Enter text to translate: ")
source_lang = input("Enter source language code (e.g., 'en'): ")
target_lang = input("Enter target language code (e.g., 'hi'): ")

try:
    translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
    print("\nTranslated Text:", translated)
except Exception as e:
    print("Error:", e)

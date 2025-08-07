!pip install googletrans==4.0.0-rc1
from googletrans import Translator

# Initialize the translator
translator = Translator()

# Input text
text = input("Enter text to translate: ")

# Choose target language
print("\nChoose target language:")
languages = {
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Hindi": "hi",
    "Chinese (Simplified)": "zh-cn",
    "Japanese": "ja",
    "Arabic": "ar"
}

for i, (name, code) in enumerate(languages.items(), 1):
    print(f"{i}. {name}")

choice = int(input("Enter your choice (1-7): "))
target_lang = list(languages.values())[choice - 1]

# Translate
translated = translator.translate(text, dest=target_lang)
print("\nTranslated Text:")
print(translated.text)



from translate import Translator

data = ["salom", "dastur", 2.5, "yordam", 34, "kitob"]

translator = Translator(from_lang="uz", to_lang="en")

translated_dict = {item: translator.translate(item) for item in data if isinstance(item, str)}

print(translated_dict)

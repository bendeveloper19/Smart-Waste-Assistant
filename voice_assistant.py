
from gtts import gTTS
import pygame
import tempfile
import os

# Initialize audio player
pygame.mixer.init()

# Translations for each waste category
announcements = {
    "plastic": {
        "en": "Plastic detected. Please place it in the dry recyclable waste collection.",
        "hi": "प्लास्टिक की पहचान हुई है। कृपया इसे सूखे पुनर्चक्रण योग्य कचरे के संग्रह में डालें।",
        "ml": "പ്ലാസ്റ്റിക് തിരിച്ചറിഞ്ഞു. ദയവായി ഇത് പുനരുപയോഗിക്കാവുന്ന ഉണങ്ങിയ മാലിന്യ ശേഖരണത്തിൽ നിക്ഷേപിക്കുക।"
    },

    "glass": {
        "en": "Glass detected. Please place it in the glass recycling collection.",
        "hi": "कांच की पहचान हुई है। कृपया इसे कांच के पुनर्चक्रण संग्रह में डालें।",
        "ml": "ഗ്ലാസ് തിരിച്ചറിഞ്ഞു. ദയവായി ഇത് ഗ്ലാസ് പുനരുപയോഗ ശേഖരണത്തിൽ നിക്ഷേപിക്കുക."
    },

    "metal": {
        "en": "Metal detected. Please place it in the metal recyclable waste collection.",
        "hi": "धातु की पहचान हुई है। कृपया इसे धातु पुनर्चक्रण संग्रह में डालें।",
        "ml": "ലോഹം തിരിച്ചറിഞ്ഞു. ദയവായി ഇത് ലോഹ പുനരുപയോഗ മാലിന്യ ശേഖരണത്തിൽ നിക്ഷേപിക്കുക."
    },

    "carton": {
        "en": "Carton detected. Please place it in the paper and cardboard recycling collection.",
        "hi": "कार्टन की पहचान हुई है। कृपया इसे कागज और गत्ते के पुनर्चक्रण संग्रह में डालें।",
        "ml": "കാർട്ടൺ തിരിച്ചറിഞ്ഞു. ദയവായി ഇത് പേപ്പർ, കാർഡ്ബോർഡ് പുനരുപയോഗ ശേഖരണത്തിൽ നിക്ഷേപിക്കുക."
    },

    "medical": {
        "en": "Medical waste detected. Please use the authorized biomedical waste disposal system.",
        "hi": "चिकित्सा अपशिष्ट की पहचान हुई है। कृपया अधिकृत जैव चिकित्सा अपशिष्ट निपटान സംവിധാനം ഉപയോഗിക്കുക.",
        "ml": "മെഡിക്കൽ മാലിന്യം തിരിച്ചറിഞ്ഞു. ദയവായി അംഗീകൃത ബയോമെഡിക്കൽ മാലിന്യ സംസ്കരണ സംവിധാനം ഉപയോഗിക്കുക."
    },

    "unknown": {
        "en": "Unknown material detected. Please identify the item manually before disposal.",
        "hi": "अज्ञात सामग्री की पहचान हुई है। कृपया निपटान से पहले वस्तु की स्वयं जांच करें।",
        "ml": "തിരിച്ചറിയാത്ത വസ്തു കണ്ടെത്തി. സംസ്കരിക്കുന്നതിന് മുമ്പ് ദയവായി അത് സ്വയം പരിശോധിക്കുക."
    }
}


def speak_trilingual(material):

    material = material.lower().strip()

    messages = announcements.get(
        material,
        announcements["unknown"]
    )

    languages = [
        ("English", "en"),
        ("Hindi", "hi"),
        ("Malayalam", "ml")
    ]

    for language_name, language_code in languages:

        print(f"\nSpeaking in {language_name}...")

        try:
            tts = gTTS(
                text=messages[language_code],
                lang=language_code,
                slow=False
            )

            with tempfile.NamedTemporaryFile(
                suffix=".mp3",
                delete=False
            ) as audio_file:
                audio_path = audio_file.name

            tts.save(audio_path)

            pygame.mixer.music.load(audio_path)
            pygame.mixer.music.play()

            # Wait until current announcement finishes
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)

            pygame.mixer.music.unload()
            os.remove(audio_path)

        except Exception as e:
            print(f"{language_name} voice error:", e)


if __name__ == "__main__":

    speak_trilingual("plastic")

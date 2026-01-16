import speech_recognition as sr
import pyttsx3
from googletrans import Translator
def speech(text, lang='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    voices = engine.getProperty('voices')
    if lang == 'en':
        engine.setProperty('voice', voices[1].id)
    elif lang == 'es':
        engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    reconginise=sr.Recognizer()
    with sr.Microphone() as source:
        print("Please say something...")
        audio_data=reconginise.listen(source)
        print("Recognizing...")
        try:
            text=reconginise.recognize_google(audio_data)
            print(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
            return None
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return None
def translate_text(text, dest_lang='en'):
    translator = Translator()
    translated = translator.translate(text, dest=dest_lang)
    return translated.text
def display_language_option():
    print("Select Language:")
    print("1. English")
    print("2. Chinese")
    print("3. Japanese")
    print("4. Korean")
    choice = input("Enter choice (1 or e): ")
    if choice == '1':
        return 'en'
    elif choice == '2':
        return 'zh'
    elif choice == '3':
        return 'ja'
    elif choice == '4':
        return 'ko'
    else:
        print("Invalid choice, defaulting to English.")
        return 'en'
def main():
    lang = display_language_option()
    text = speech_to_text()
    if text:
        translated_text = translate_text(text, dest_lang=lang)
        print(f"Translated Text: {translated_text}")
        speech(translated_text, lang=lang)
if __name__ == "__main__":   
    main()  
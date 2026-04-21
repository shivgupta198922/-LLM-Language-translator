import speech_recognition as sr
from datetime import datetime
from googletrans import Translator

recognizer = sr.Recognizer()
translator = Translator()

recognizer.pause_threshold = 1
recognizer.energy_threshold = 300

language_codes = {
    "english": "en",
    "tamil": "ta",
    "telugu": "te",
    "hindi": "hi",
    "kannada": "kn",
    "malayalam": "ml"
}

print("\nAvailable Languages (Speech Input):")
for lang in language_codes:
    print("-", lang.capitalize())

input_lang = input("\nEnter speech language: ").strip().lower()

if input_lang not in language_codes:
    print("Unsupported language! Defaulting to English.")
    input_lang = "english"

input_code = language_codes[input_lang]

print("\nAvailable Languages (Translation Output):")
for lang in language_codes:
    print("-", lang.capitalize())

output_lang = input("\nEnter translation language: ").strip().lower()

if output_lang not in language_codes:
    print("Unsupported language! Defaulting to English.")
    output_lang = "english"

output_code = language_codes[output_lang]

print("\nSpeech Recognition + Translation Started...")
print("Say 'stop listening' to exit.\n")

try:
    with sr.Microphone() as source:

        print("Adjusting for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        while True:
            try:
                print("Listening...")
                audio = recognizer.listen(source, timeout=5)

                text = recognizer.recognize_google(audio, language=input_code)

                translated = translator.translate(text, dest=output_code).text

                timestamp = datetime.now().strftime("%H:%M:%S")

                output = f"[{timestamp}] {input_lang.capitalize()}: {text} | {output_lang.capitalize()}: {translated}"
                print(output)

                with open("speech_transcript.txt", "a", encoding="utf-8") as file:
                    file.write(output + "\n")
                if "stop listening" in text.lower():
                    print("Stopping recognition...")
                    break

            except sr.WaitTimeoutError:
                print("No speech detected...")

            except sr.UnknownValueError:
                print("Could not understand audio.")

            except sr.RequestError:
                print("Speech service unavailable or internet issue.")

except KeyboardInterrupt:
    print("\nProgram stopped by user.")

print("\nTranscript saved to speech_transcript.txt")

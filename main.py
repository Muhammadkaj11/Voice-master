import random
import pyttsx3

# Initialize pyttsx3
engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.setProperty("volume", 0.9)

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def get_samples():
    return [
        "Hello! I am your computer!",
        "Python is awesome!",
        "This is AI speaking!",
        "Welcome to the future!",
        "Never give up on learning!",
        "AI can be fun and helpful!",
        "Speak your thoughts into code!"
    ]

def main():
    print("🎤 VOICE MASTER+")
    speak("Hello! Type something for me to say!")

    while True:
        user_input = input("\n🎤 You: ").strip().lower()
        
        if user_input == "quit":
            speak("Goodbye!")
            print("Goodbye!")
            break
        elif user_input == "sample":
            sample = random.choice(get_samples())
            print(f"🎤 Computer: {sample}")
            speak(sample)
        elif user_input:
            print(f"🎤 Computer: {user_input}")
            speak(user_input)
        else:
            speak("Please type something!")

if __name__ == "__main__":
    main()
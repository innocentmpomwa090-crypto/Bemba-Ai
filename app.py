# Bemba-Ai - Chatbot + Translator

bemba_dict = {
    "hello": "mulishani",
    "how are you": "muli shani",
    "thank you": "natotela",
    "good morning": "mwauka bwino",
    "goodbye": "shalapo",
    "water": "amenshi",
    "food": "ifyakulya",
    "love": "icitemwiko",
    "friend": "mubiyo",
    "yes": "ee",
    "no": "awe"
}

def translate(text):
    text = text.lower().strip()
    return bemba_dict.get(text, "Sorry, I don't know that one yet in Bemba.")

print("Bemba-Ai is ready! Type 'bye' to stop.")
print("You can chat in English and I will reply in Bemba.")

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bemba-Ai: Shalapo! (Goodbye!)")
        break
    print("Bemba-Ai:", translate(user))

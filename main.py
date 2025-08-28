import random
import datetime

def chatbot():
    print("Chatbot: Hello! I am your rule-based chatbot. Type 'bye' to exit.\n")


    responses = {
        "hello": ["Hi there!", "Hello 👋", "Hey! How can I help you today?"],
        "how are you": ["I'm fine, thanks!", "Doing great, what about you?", "All good here!"],
        "bye": ["Goodbye!", "See you later!", "Bye! Take care 👋"],
        "name": ["I'm your chatbot 🤖", "You can call me PyBot!", "I don’t have a human name, but I’m always here."],
        "time": [f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"],
        "date": [f"Today's date is {datetime.datetime.now().strftime('%d-%m-%Y')}"],
        "help": [
            "You can try: hello, how are you, bye, your name, time, date",
            "I can respond to: greetings, small talk, and basic questions!"
        ],
        "default": [
            "Sorry, I don’t understand that.",
            "Could you rephrase?",
            "Hmm, I'm not sure about that."
        ]
    }

    while True:
        user_input = input("You: ").lower().strip()


        if user_input == "bye":
            print("Chatbot:", random.choice(responses["bye"]))
            break


        elif "hello" in user_input:
            print("Chatbot:", random.choice(responses["hello"]))
        elif "how are you" in user_input:
            print("Chatbot:", random.choice(responses["how are you"]))
        elif "your name" in user_input or "name" in user_input:
            print("Chatbot:", random.choice(responses["name"]))
        elif "time" in user_input:
            print("Chatbot:", random.choice(responses["time"]))
        elif "date" in user_input:
            print("Chatbot:", random.choice(responses["date"]))
        elif "help" in user_input:
            print("Chatbot:", random.choice(responses["help"]))
        else:
            print("Chatbot:", random.choice(responses["default"]))


if __name__ == "__main__":
    chatbot()

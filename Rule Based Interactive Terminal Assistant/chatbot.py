import json
import re

# Load the FAQ dataset
try:
    with open("sample_faq.json", "r", encoding="utf-8") as file:
        data = json.load(file)

except FileNotFoundError:
    print("Error: FAQ dataset file not found.")
    exit()

except json.JSONDecodeError:
    print("Error: Invalid JSON file.")
    exit()


# Display chatbot introduction
print("=" * 45)
print("       DATHEON CUSTOMER SUPPORT CHATBOT")
print("=" * 45)
print("Hello! How can I help you today?")
print("Type 'bye', 'exit' or 'quit' to end the chat.")

# Store greeting patterns
greetings = data["greetings"]

# Start conversation
while True:

    user_input = input("\nYou: ").strip().lower()

    # Handle empty input
    if not user_input:
        print("Bot: Please enter a message.")
        continue

    # Handle exit commands
    if re.fullmatch(r"(bye|exit|quit)", user_input):
        print("Bot: Thank you for chatting with us. Goodbye!")
        break

    responses = []

    # Greeting detection
    for greeting in greetings:
        pattern = r"\b" + re.escape(greeting) + r"\b"

        if re.search(pattern, user_input):
            responses.append("Hello! Welcome to Datheon Support.")
            break

    # FAQ keyword matching
    faq_patterns = {
        "hours": r"\b(hours?|timings?|opening|closing|open|close)\b",
        "submission": r"\b(submit|submission|internship project|github)\b",
        "certificate": r"\b(certificate|certification|certificates)\b"
    }

    # Match user input with FAQ questions
    for intent, pattern in faq_patterns.items():

        if re.search(pattern, user_input):

            for faq in data["faqs"]:

                question = faq["question"].lower()

                if (
                    (intent == "hours" and "hours of operation" in question)
                    or
                    (intent == "submission" and "submit my internship project" in question)
                    or
                    (intent == "certificate" and "certificate" in question)
                ):
                    responses.append(faq["answer"])

    # Display responses
    if responses:
        for response in responses:
            print("Bot:", response)

    else:
        print("Bot: Sorry, I didn't understand that.")
        print("Bot: Please ask about business hours, project submission or certificates.")

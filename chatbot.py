
import re
import json


responses = {
    "greeting": "Hello! How can I help you?",
    "business_hours": "Our business hours are Monday to Saturday, 9 AM to 6 PM.",
    "products": "We offer different products. Please contact our sales team for product details.",
    "services": "We provide customer support and product-related services.",
    "pricing": "Our product prices depend on the type and quantity ordered.",
    "contact": "You can contact our support team through support@example.com.",
    "location": "Our office is located in Chennai.",
    "thanks": "You're welcome! Happy to help.",
    "goodbye": "Goodbye! Have a nice day!"
}


faqs = {
    "delivery": "Delivery usually takes 3 to 5 business days.",
    "payment": "We accept online payments, debit cards and credit cards.",
    "return": "Products can be returned according to our return policy.",
    "support": "Our customer support team is available during business hours."
}


def identify_intent(user_input):

    if re.search(r"\b(hi|hello|hey|good morning|good evening)\b", user_input):
        return "greeting"


    elif re.search(r"\b(hours|timing|open|close|working time)\b", user_input):
        return "business_hours"

   
    elif re.search(r"\b(product|products|item|items)\b", user_input):
        return "products"

  
    elif re.search(r"\b(service|services)\b", user_input):
        return "services"

    elif re.search(r"\b(price|pricing|cost|rate)\b", user_input):
        return "pricing"

    elif re.search(r"\b(contact|email|phone|number)\b", user_input):
        return "contact"

   
    elif re.search(r"\b(location|address|office|where)\b", user_input):
        return "location"


    elif re.search(r"\b(thanks|thank you|thank)\b", user_input):
        return "thanks"


    elif re.search(r"\b(delivery|deliver|shipping)\b", user_input):
        return "delivery"

    elif re.search(r"\b(payment|pay|card)\b", user_input):
        return "payment"

    elif re.search(r"\b(return|refund|exchange)\b", user_input):
        return "return"

    elif re.search(r"\b(support|help)\b", user_input):
        return "support"

    else:
        return "unknown"


def chatbot():

    print("======================================")
    print("       WELCOME TO PYTHON CHATBOT")
    print("======================================")

    print("Hello! I am your virtual assistant.")
    print("Ask me about business hours, products, services and FAQs.")
    print("Type 'bye', 'exit' or 'quit' to end the conversation.")

    while True:

        user_input = input("\nYou: ").lower().strip()

        if re.fullmatch(r"(bye|exit|quit)", user_input):
            print("Bot:", responses["goodbye"])
            break

        intent = identify_intent(user_input)

   
        if intent in responses:
            print("Bot:", responses[intent])

        elif intent in faqs:
            print("Bot:", faqs[intent])

        else:
            print("Bot: Sorry, I didn't understand that.")
            print("Bot: Please ask me about products, services, business hours or FAQs.")

if __name__ == "__main__":
    chatbot()

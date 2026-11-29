Project Overview

This project is a simple rule-based chatbot developed using Python. It interacts with users through the terminal by identifying keywords and matching user questions with predefined responses.

The chatbot uses regular expressions to recognize user intentions and provides answers to common questions about business hours, products, services, pricing, and frequently asked questions (FAQs).

Features

Displays a welcome message.

Recognizes greetings such as Hello, Hi, and Hey.

Identifies user intentions using keywords.

Uses regular expressions (re) to recognize patterns.

Answers questions about:

Business hours

Products

Services

Pricing

Contact information

Office location

Provides answers to FAQs about delivery, payment, returns, and customer support.

Displays fallback responses for unrecognized questions.

Allows users to exit using bye, exit, or quit.

Technologies Used

Python

Regular Expressions (re)

JSON (json)

Project Structure

Task_4_Chatbot/
│
├── chatbot.py
└── README.md

How to Run the Project

Step 1: Install Python

Ensure Python is installed on your system.

Step 2: Open the Project

Open the Task_4_Chatbot folder in Visual Studio Code.

Step 3: Run the Program

Open the terminal and execute:

python chatbot.py

Step 4: Interact with the Chatbot

Enter your questions in the terminal and receive automated responses.

Sample Interaction

======================================
       WELCOME TO PYTHON CHATBOT
======================================

Hello! I am your virtual assistant.
Ask me about business hours, products, services and FAQs.

You: Hello
Bot: Hello! How can I help you?

You: What are your business hours?
Bot: Our business hours are Monday to Saturday, 9 AM to 6 PM.

You: How long is delivery?
Bot: Delivery usually takes 3 to 5 business days.

You: Thank you
Bot: You're welcome! Happy to help.

You: bye
Bot: Goodbye! Have a nice day!

Learning Outcomes

Through this project, I learned:

How to create functions in Python.

How to use dictionaries to store predefined responses.

How to use regular expressions for keyword and pattern matching.

How to implement loops and conditional statements.

How to handle unknown user inputs.

How to build a simple interactive terminal-based chatbot.

Conclusion

This project demonstrates the development of a basic rule-based chatbot using Python. It provides automated responses to predefined user queries and demonstrates fundamental concepts of Python programming, pattern recognition, and user interaction.
# CodeAlpha Internship - Task 4

## Basic Chatbot - NOVA

### Project Description

This project is a simple rule-based chatbot named **NOVA**, developed in Python as part of the CodeAlpha Internship - Task 4.

NOVA interacts with the user through the command line and provides predefined responses to common messages such as greetings, questions about the chatbot, help requests, and goodbye messages.

### Objectives

* Learn the basics of chatbot development.
* Practice Python functions and conditional statements.
* Handle user input.
* Create a simple rule-based conversation system.
* Use string processing techniques.
* Build an interactive command-line application.

### Technologies Used

* Python 3
* Functions
* Conditional Statements
* String Methods
* Command Line / Terminal

### How NOVA Works

1. The program starts and displays the NOVA chatbot interface.
2. The user enters a message.
3. The input is converted to lowercase and unnecessary spaces are removed.
4. NOVA checks the input against predefined commands.
5. NOVA returns an appropriate response.
6. The conversation continues until the user enters `bye` or `goodbye`.

### Supported Commands

| User Input          | NOVA Response               |
| ------------------- | --------------------------- |
| `hello`             | Greeting response           |
| `hi`                | Greeting response           |
| `how are you`       | Provides a status response  |
| `what is your name` | Introduces NOVA             |
| `help`              | Displays available commands |
| `bye`               | Ends the conversation       |
| `goodbye`           | Ends the conversation       |

### Project Structure

```text
CodeAlpha_NOVA_Chatbot/
│
├── nova_chatbot.py
└── README.md
```

### How to Run

Make sure Python is installed on your computer.

Open the terminal in the project folder and run:

```bash
python nova_chatbot.py
```

### Example

```text
==================================================
                 NOVA
              BASIC CHATBOT
==================================================
Type 'bye' to exit the chatbot.

You: hello
NOVA: Hi! How can I help you?

You: what is your name
NOVA: I'm NOVA, your chatbot.

You: help
NOVA: You can say hello, ask how I am, ask my name, or say bye.

You: bye
NOVA: Goodbye! Have a nice day!
```

### Features

* Simple rule-based chatbot
* Interactive command-line interface
* Greeting responses
* Help command
* Chatbot name identification
* Goodbye command
* Case-insensitive input
* Unknown input handling
* Easy to understand and modify

### Concepts Used

* Functions
* `if-elif-else` statements
* `while` loops
* String methods
* User input
* Return statements
* Boolean conditions

### Error and Input Handling

NOVA converts user input to lowercase and removes extra spaces using:

```python
user_input.lower().strip()
```

If the chatbot does not recognize the user's message, it responds with:

```text
Sorry, I don't understand that.
```

### Internship Details

**Program:** CodeAlpha Internship
**Task:** Task 4 - Basic Chatbot
**Chatbot Name:** NOVA
**Language:** Python

### License

This project was created for educational and internship purposes.

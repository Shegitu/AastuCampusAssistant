
responses ={
    "hi":"Hello! Welcome to AASTU Campus Assistant. How can I help you today?",
    "hello": "Hello! Welcome to AASTU Campus Assistant. How can I help you today?",
    "hey": "Hello! Welcome to AASTU Campus Assistant. How can I help you today?",
    "what courses are offered":"AASTU offers courses like Software Engineering, EME, Civil,Electrical, biotech, food, industrial, chemical, enviromental,mining, geology",
    "who is the department head of swe": "The head of the Software Engineering Department is Mr. Getnet Grima.",
    "what is the department office hours": "The department office is open from 8:00 AM to 5:00 PM, Monday to Friday.",
    "how to contact administration": "You can contact administration at admin@aastu.edu.et",
    "what is the university website" : "The official website is https://www.aastu.edu.et",
    "bye": "Goodbye! Have a nice day at AASTU!",
    "exit": "Goodbye! Have a nice day at AASTU!"
}
import string 
while True:
    user_input = input("You: ").lower()
    user_input = user_input.translate(str.maketrans('', '', string.punctuation))
    

    if user_input == "bye" or user_input == "exit":
        bot_reply = "Goodbye! Have a nice day at AASTU!"
        print(bot_reply)
        with open("chat_history.txt", "a") as f:
            f.write(f"You: {user_input}\n")
            f.write(f"Bot: {bot_reply}\n")
        break
 
    elif user_input in responses:
        bot_reply = responses[user_input]
    elif "hi" in user_input or "hello" in user_input:
        bot_reply = "Hello! Welcome to AASTU Campus Assistant. How can I help you today?"
    elif "course" in user_input or "program" in user_input:
        bot_reply = "AASTU offers courses like Software Engineering, EME, Civil, Electrical, Biotech, Food, Industrial, Chemical, Environmental, Mining, Geology."
    else:
        bot_reply = "Sorry, I don't understand."
         
    print(bot_reply)
with open("chat_history.txt", "a") as f:
    f.write(f"You: {user_input}\n")
    f.write(f"Bot: {bot_reply}\n")




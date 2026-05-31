import datetime

def chatbot():
    # ANSI escape codes for colors
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BOLD = '\033[1m'
    END = '\033[0m'

    print(f"\n{HEADER}{BOLD}==========================================")
    print("        CHATBOT INITIALIZED             ")
    print("=========================================={END}")
    print(f"{GREEN}Chatbot: Hello! I'm here to help. (Type 'bye' to exit){END}\n")
    
    while True:
        user_input = input(f"{BOLD}{YELLOW}You:{END} ").lower()
        
        # Extended logical input-output pairs
        if "hello" in user_input or "hi" in user_input:
            print(f"{BLUE}Chatbot: Hi there! What can I do for you today?{END}")
            
        elif "how are you" in user_input:
            print(f"{BLUE}Chatbot: I'm operating within normal parameters, thank you!{END}")
            
        elif "your name" in user_input:
            print(f"{BLUE}Chatbot: I'm just a simple Python script, but you can call me Bot!{END}")
            
        elif "time" in user_input:
            now = datetime.datetime.now().strftime("%H:%M")
            print(f"{BLUE}Chatbot: The current time is {now}.{END}")
        
        elif "date" in user_input or "today" in user_input:
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            print(f"{BLUE}Chatbot: Today is {today}.{END}")
            
        # Added day and month functions
        elif "day of the week" in user_input:
            day = datetime.datetime.now().strftime("%A")
            print(f"{BLUE}Chatbot: Today is {day}.{END}")

        elif "month" in user_input:
            month = datetime.datetime.now().strftime("%B")
            print(f"{BLUE}Chatbot: We are currently in the month of {month}.{END}")
            
        elif "thank" in user_input:
            print(f"{BLUE}Chatbot: You're very welcome!{END}")
            
        elif "what can you do" in user_input or "help" in user_input:
            print(f"{BLUE}Chatbot: I can tell you the time, date, day, month, introduce myself, or just chat. Feel free to ask!{END}")
            
        elif "bye" in user_input:
            print(f"{BLUE}Chatbot: Goodbye! Have a great day!{END}")
            break
            
        else:
            print(f"{BLUE}Chatbot: That's interesting! Could you tell me more about that?{END}")
        
        print("-" * 40)

# Run the chatbot
if __name__ == "__main__":
    chatbot()

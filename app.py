def simple_chatbot():
    """
    A simple function to simulate a chatbot conversation.
    """
    print("Hi! I'm a simple chatbot. Type 'bye' to exit.")
    
    while True:
        # Get user input and convert it to lowercase
        user_input = input("You: ").lower()
        
        # Check for keywords and respond
        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello there!")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, but I'm doing great! How can I help you?")
        elif "name" in user_input:
            print("Chatbot: You can call me Gemini Junior.")
        elif "bye" in user_input or "exit" in user_input:
            print("Chatbot: Goodbye! Have a great day.")
            break # Exit the loop
        else:
            print("Chatbot: Sorry, I don't understand that. Try asking something else.")

if __name__ == "__main__":
    simple_chatbot()
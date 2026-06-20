def chatbot():
    print("ChatBot: welcome,how can i help you?,please type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()

        if user_input == "hi" or user_input == "hello":
            print("ChatBot: Hi!,how its going?")

        elif user_input == "how are you":
            print("ChatBot: I'm fine, thanks!,")

        elif user_input == "how can you help me":
            print("ChatBot: i can help you with various tasks like answering questions, providing information, and assisting with daily tasks.")

        elif user_input == "thankyou":
            print("ChatBot: happy to assist,")

        elif user_input == "bye":
            print("ChatBot:bye! have a nice day!")
            break

        else:
            print("ChatBot: Sorry, I don't understand.")

# Run the chatbot
chatbot()
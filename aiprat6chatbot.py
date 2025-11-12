# Simple Chatbot for Customer Support (Bookstore Example)

print("BookBot: Hello! I’m BookBot. How can I help you today?")

while True:
    user = input("You: ").lower()
    if "hi" in user or "hello" in user:
        print("BookBot: Hi there! How can I assist you?")
    elif "book" in user or "buy" in user:
        print("BookBot: We have 'AI Basics', 'Python 101', and 'Data Science Made Easy'. Which one would you like?")
    elif "price" in user:
        print("BookBot: 'AI Basics' costs ₹499, 'Python 101' costs ₹399, and 'Data Science Made Easy' costs ₹599.")
    elif "order" in user:
        print("BookBot: Please provide the book name you want to order.")
    elif "thank" in user:
        print("BookBot: You're welcome! Happy reading ")
    elif "bye" in user or "exit" in user:
        print("BookBot: Goodbye! Have a great day.")
        break
    else:
        print("BookBot: Sorry, I didn’t understand that. Can you rephrase?")

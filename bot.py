print("🎓 Course Assistant Bot")

while True:
    user = input("You: ").lower()

    # Exit condition
    if user == "exit" or user == "thats all":
        print("Bot: Thank you for chatting. Have a great day! 😊")
        break

    # Greeting
    elif "hello" in user or "hi" in user:
        print("Bot: Hello! 👋 How can I assist you with course information today?")

    # Course information
    elif "course" in user or "program" in user:
        print("Bot: We offer courses in IT, Business, Engineering, and Health Sciences.")
        
    # Application process
    elif "apply" in user or "admission" in user:
        print("Bot: To apply, please visit our website and fill out the online application form. You will need to submit your academic transcripts and a copy of your ID.")

    # Fees
    elif "fee" in user or "cost" in user or "price" in user:
        print("Bot: Course fees vary by program, but they typically range from Ksh 50,000 to Ksh 150,000 per semester.")

    # Application deadline
    elif "deadline" in user or "apply" in user:
        print("Bot: The application deadline for the next intake is 30th April.")

    # Contact information
    elif "contact" in user or "email" in user or "phone" in user:
        print("Bot: You can contact us at info@university.ac.ke or call 0700 123 456.")

    # Location
    elif "location" in user or "where" in user:
        print("Bot: Our main campus is located in Nairobi.")
        
    # Scholarships    
    elif "scholarship" in user or "financial aid" in user:
        print("Bot: We offer various scholarships based on merit and need. Please visit our website for more details.")
        
    # Mode of study
    elif "mode" in user or "study" in user or "online" in user:
        print("Bot: We offer both on-campus and online courses to accommodate different learning preferences.")  
        
    # More information
    elif "more" in user or "details" in user:
        print("Bot: For more detailed information, please visit our website or contact our admissions office.")
        
    # Default fallback
    else:
        print("Bot: I'm sorry, I didn't understand that. Could you please rephrase your question? 😊")
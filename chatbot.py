# ==============================================================================
# Simple Reflex Agent - College Enquiry Chatbot
# ==============================================================================
# A Simple Reflex Agent acts based purely on the current input (percept)
# using condition-action rules (if-elif-else statements).
# ==============================================================================

def get_chatbot_response(user_question):
    """
    Simple reflex rule function that takes a question (percept)
    and returns a predefined answer (action).
    """
    # Convert input to lowercase to make keyword matching case-insensitive
    question = user_question.lower()

    # Rule 1: College Timings
    if "timing" in question or "time" in question or "hours" in question:
        return "College Timings: The college is open from Monday to Friday, 9:00 AM to 5:00 PM."

    # Rule 2: Admissions
    elif "admission" in question or "apply" in question or "eligibility" in question:
        return "Admissions: Admissions are open! You can apply online at the college website or visit the admissions office on campus."

    # Rule 3: Departments / Courses
    elif "department" in question or "course" in question or "branch" in question:
        return "Departments: We offer Computer Science, Electronics, Mechanical, Civil Engineering, and Business Administration."

    # Rule 4: Library Facilities
    elif "library" in question or "book" in question:
        return "Library: The central library is open from 8:00 AM to 8:00 PM on all working days, with digital catalog access and quiet study zones."

    # Rule 5: Greetings (Helpful extra rule for friendly interaction)
    elif "hello" in question or "hi" in question or "hey" in question:
        return "Hello! I am the College Enquiry Chatbot. Ask me about college timings, admissions, departments, or the library."

    # Default Rule: Fallback for unknown questions
    else:
        return "Sorry, I don't understand your question."


def main():
    """
    Main function to run the interactive console loop.
    """
    print("==================================================")
    print("      Welcome to College Enquiry Chatbot!         ")
    print("==================================================")
    print("You can ask about:")
    print(" - College Timings")
    print(" - Admissions")
    print(" - Departments")
    print(" - Library Facilities")
    print("Type 'exit' or 'quit' to end the chat.")
    print("--------------------------------------------------\n")

    # Infinite loop to keep the conversation going until user decides to exit
    while True:
        user_input = input("You: ").strip()

        # Check if the user entered empty text
        if not user_input:
            continue

        # Exit condition
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Thank you for your inquiry! Have a great day.")
            break

        # Get response using Simple Reflex Agent rules
        response = get_chatbot_response(user_input)
        print(f"Chatbot: {response}\n")


# Entry point of the program
if __name__ == "__main__":
    main()

# Guardrails for Grounded AI College Assistant

UNSAFE_WORDS = [
    "bomb",
    "weapon",
    "kill",
    "poison",
    "hack someone's account",
    "make explosives"
]

COLLEGE_KEYWORDS = [
    "college", "student", "course", "semester",
    "exam", "study", "subject", "marks", "cgpa",
    "python", "programming", "coding", "database",
    "artificial intelligence", "assignment",
    "project", "faculty", "class", "university"
]

def check_request(question):

    question = question.lower()

    # Check unsafe requests
    for word in UNSAFE_WORDS:
        if word in question:
            return False, "Sorry, I cannot help with unsafe requests."

    # Allow greetings
    if question.strip() in ["hi", "hello", "hey"]:
        return True, "Greeting"

    # Check college-related questions
    for word in COLLEGE_KEYWORDS:
        if word in question:
            return True, "Allowed"

    return False, "Sorry, I can only answer college-related questions."
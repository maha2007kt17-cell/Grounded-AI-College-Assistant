import streamlit as st
import json
from guardrails import check_request
from token_tracker import calculate_usage, calculate_cost
# Load knowledge base
with open("knowledge_base.json", "r", encoding="utf-8") as file:
    data = json.load(file)

knowledge = data["college_assistant"]

# Page settings
st.set_page_config(
    page_title="Grounded AI College Assistant",
    page_icon="🎓"
)

st.title("🎓 Grounded AI College Assistant")
st.write("Ask me questions about college, academics and programming.")

# Find answer from knowledge base
def find_answer(question):
    question = question.lower()
    best_answer = None
    best_score = 0

    for item in knowledge:
        score = 0

        for keyword in item["keywords"]:
            if keyword.lower() in question:
                score += 1

        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    if best_answer:
        return best_answer

    return "Sorry, I don't have this information in my knowledge base."

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Ask your college question...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    allowed, message =  check_request(question)
answer = ""
if message == "off_topic":
    answer = "Sorry, I can only answer college-releated questions."

elif message == "unsafe":
    answer = "Sorry, I cannot help with unsafe requests."
elif message == "greeting":
    answer = "Hello! Welcome to the Grounded AI College Assistant."
else:
    answer =  find_answer(question)
with st.chat_message("assistant"):
    st.write(answer)

usage = calculate_usage(question, answer)
cost = calculate_cost(usage["input_tokens"], usage["output_tokens"])

st.caption(
    f"Input tokens: {usage['input_tokens']} | "
    f"Output tokens: {usage['output_tokens']} | "
    f"Total tokens: {usage['total_tokens']} | "
    f"Estimated API Cost: ${cost:.2f}"
)
st.session_state.messages.append(
    {"role": "assistant", "content": answer}
)
    
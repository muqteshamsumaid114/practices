import streamlit as st


def get_response(message: str) -> str:
    """Return a placeholder response for the given user message.

    For now this simply echoes the input. In a real implementation this would
    call an LLM or other backend service.
    """
    return f"You said: {message}"


def main() -> None:
    st.title("Chatbot Demo")
    user_input = st.text_input("You:", "")
    if st.button("Send"):
        if user_input:
            response = get_response(user_input)
            st.write("Bot:", response)
        else:
            st.write("Please enter a message.")


if __name__ == "__main__":
    main()

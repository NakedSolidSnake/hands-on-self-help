import streamlit as st
import ollama

def load_model():
    # Load the Ollama model
    host = "http://localhost:11434"  # Replace with your Ollama host if different
    return ollama.Client(host=host)


def main ():
    llm_client = load_model()
    model = "llama3.2:3b"

    st.title("Sit with discomfort")
    st.write("This app helps you sit with discomfort and reflect on it.")

    discomfort = st.text_area("Describe your discomfort:", height=150)

    if st.button ("Submit"):
        if discomfort:
            st.success("Thank you for sharing your discomfort. Let's reflect on it together.")

            prompt = f"Reflect on this discomfort: {discomfort}. Provide a thoughtful and humorous quote or insight."

            generated_response = llm_client.generate(prompt=prompt, model=model, stream=True)
            st.write("Here's a reflection on your discomfort:")

            response = ""

            with st.empty():
                for chunk in generated_response:
                    response += chunk ["response"]
                    st.write(response)

            st.write("Remember, it's okay to feel discomfort. It's a part of being human. Take a deep breath and allow yourself to feel.")

        else:
            st.warning("Please enter your discomfort before submitting.")

if __name__ == "__main__":
    main()
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="Simple Chat App",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Simple Chat App")

# Initialize Groq client
@st.cache_resource
def get_groq_client():
    return Groq(api_key=st.secrets["GROQ_API_KEY"])

client = get_groq_client()

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",  # Free model
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant."},
                        *st.session_state.messages
                    ],
                    max_tokens=1024,
                    temperature=0.7
                )
                assistant_message = response.choices[0].message.content
                st.markdown(assistant_message)
                
                # Add assistant message to history
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": assistant_message
                })
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Sidebar with clear button
with st.sidebar:
    st.header("Options")
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    st.markdown("### About")
    st.markdown("This is a simple chat app using Groq's free LLM API.")
    st.markdown("[Get your free API key](https://console.groq.com/keys)")

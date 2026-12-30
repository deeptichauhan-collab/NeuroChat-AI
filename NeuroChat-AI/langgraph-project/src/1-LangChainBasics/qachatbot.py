
import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
import textwrap


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NeuroChat AI",
    page_icon="🎀",
    layout="wide"
)


# ==========================================
# 2. CUSTOM CSS - PINK + CREAM THEME
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #FFF8ED, #FCE9E9);
    color: #59434A;
}

/* Main title */
h1 {
    color: #A85D72 !important;
    font-weight: 800;
    animation: fadeIn 1.2s ease-in-out;
}

/* Other headings */
h2, h3 {
    color: #9C6272 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #F8DDE3, #FFF3E8);
}

/* Sidebar header */
[data-testid="stSidebar"] h2 {
    color: #92596B !important;
}

/* Buttons */
.stButton > button {
    background: #DDA6B2;
    color: #593E46;
    border: 1px solid #E8C1C9;
    border-radius: 12px;
    font-weight: 600;
    transition: all 0.3s ease;
}

/* Button hover */
.stButton > button:hover {
    background: #CA899B;
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 5px 12px #DDA6B255;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #FFFDF8;
    border: 1px solid #F1DCE0;
    border-radius: 16px;
    padding: 12px;
    margin-bottom: 12px;
    animation: slideUp 0.5s ease;
}

/* Input fields */
.stTextInput input {
    border-radius: 10px;
    border-color: #E5BFC8;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #E8C1C9;
    border-radius: 15px;
    background: #FFFDF8;
}

/* Divider */
hr {
    border-color: #E8C1C9;
}

/* Fade animation */
@keyframes fadeIn {
    from {
        opacity: 0;
    }
    to {
        opacity: 1;
    }
}

/* Slide animation */
@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. TITLE AND DESCRIPTION
# ==========================================

st.title("NeuroChat AI")

st.markdown(
    "✨ Your little corner of intelligence, creativity & innovation."
)

st.caption("🧠 Powered by LangChain + Groq")

st.divider()


# ==========================================
# 4. INITIALISE CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==========================================
# 5. SIDEBAR SETTINGS
# ==========================================

with st.sidebar:

    st.header("🎀 AI Control Center")

    st.caption("Customize your chatbot experience ✨")

    st.divider()

    # API Key
    api_key = st.text_input(
        "🔑 GROQ API Key",
        type="password",
        help="Get your free API key at console.groq.com"
    )

    st.markdown(
        "[✨ Get your free API key](https://console.groq.com/keys)"
    )

    st.divider()

    # Model Selection
    st.subheader("🤖 Choose Your Model")

    model_name = st.selectbox(
        "Select AI Model",
        [
            "openai/gpt-oss-safeguard-20b",
            "llama-3.1-8b-instant",
            "qwen/qwen3.8-27b"
        ],
        index=0
    )

    st.divider()

    # Clear Chat
    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.markdown("---")

    st.caption("🌷 Made with love using LangChain & Groq")


# ==========================================
# 6. INITIALISE LLM AND CREATE CHAIN
# ==========================================

@st.cache_resource
def get_chain(api_key, model_name):

    if not api_key:
        return None

    # Initialise Groq model
    llm = ChatGroq(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=0.7,
        streaming=True
    )

    # Create prompt template
    prompt = ChatPromptTemplate.from_messages([

        (
            "system",
            "You are a helpful AI assistant powered by Groq. "
            "Answer questions clearly, accurately and concisely."
        ),

        ("human", "{question}")

    ])

    # Create LangChain
    chain = prompt | llm | StrOutputParser()

    return chain


# ==========================================
# 7. GET CHAIN
# ==========================================

chain = get_chain(api_key, model_name)


# ==========================================
# 8. API KEY WARNING
# ==========================================

if not chain:

    st.warning(
        "🔑 Please enter your GROQ API key in the sidebar to start chatting!"
    )


# ==========================================
# 9. CHATBOT INTERFACE
# ==========================================

else:



# Welcome message for new users
 if not st.session_state.messages:

    welcome_html = """
    <div style="
        background: linear-gradient(120deg, #F8DDE3, #FFF8ED);
        padding: 28px;
        border-radius: 20px;
        text-align: center;
        border: 1px solid #E8C1C9;
    ">
        <h2 style="color:#A85D72;">
            🌷 Hello, Welcome!
        </h2>

        <p style="color:#59434A; font-size:17px;">
            I'm your personal AI assistant.
        </p>

        <p style="color:#A85D72;">
            Ask • Explore • Learn • Create ✨
        </p>
    </div>
    """

    st.html(textwrap.dedent(welcome_html))



    # Display previous messages
    for message in st.session_state.messages:

        avatar = (
            "🧑‍💻"
            if message["role"] == "user"
            else "🤖"
        )

        with st.chat_message(
            message["role"],
            avatar=avatar
        ):

            st.markdown(message["content"])


    # ======================================
    # 10. CHAT INPUT
    # ======================================

    if question := st.chat_input("💬 Ask me anything..."):

        # Store user message
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        # Display user message
        with st.chat_message("user", avatar="🧑‍💻"):

            st.markdown(question)


        # ==================================
        # 11. GENERATE AI RESPONSE
        # ==================================

        with st.chat_message("assistant", avatar="🤖"):

            message_placeholder = st.empty()

            full_response = ""

            try:

                # Stream response
                for chunk in chain.stream({
                    "question": question
                }):

                    full_response += chunk

                    message_placeholder.markdown(
                        full_response + "▌"
                    )

                # Final response
                message_placeholder.markdown(full_response)

                # Store assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": full_response
                })

            except Exception as e:

                st.error(f"⚠️ Error: {str(e)}")


# ==========================================
# 12. EXAMPLE QUESTIONS
# ==========================================

st.divider()

st.markdown("### 💡 Try These Examples")

col1, col2 = st.columns(2)

with col1:

    st.markdown("🌸 What is LangChain?")

    st.markdown("🚀 Explain Groq's LPU Technology")

with col2:

    st.markdown("💻 How do I learn Programming?")

    st.markdown("✨ Write a haiku about AI")


# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    
    <div style="text-align:center; color:#A85D72; padding:15px;">
        <p> Built with LangChain & Groq</p>
        <p>✨ Experience the speed of AI!</p>
    </div>
    """,
    unsafe_allow_html=True
)

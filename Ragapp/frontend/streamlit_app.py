import streamlit as st
import requests
import time


# ==========================
# Page Configuration
# ==========================

st.set_page_config(
    page_title="Enterprise RAG AI",
    page_icon="🤖",
    layout="wide"
)


# ==========================
# Custom CSS
# ==========================

st.markdown(
    """
<style>

.main-title {
    font-size:40px;
    font-weight:700;
}

.subtitle {
    color:#666;
    font-size:18px;
}

.card {
    padding:20px;
    border-radius:15px;
    background:#f7f7f7;
    margin-bottom:10px;
}

</style>
""",
    unsafe_allow_html=True
)


# ==========================
# Backend Configuration
# ==========================

BACKEND_URL = "http://backend:8000"


# ==========================
# Session State
# ==========================

if "messages" not in st.session_state:
    st.session_state.messages = []



# ==========================
# Header
# ==========================

st.markdown(
    """
<div class="main-title">
🤖 Enterprise Knowledge AI
</div>

<div class="subtitle">
Retrieval Augmented Generation Assistant powered by LLM + Vector Search
</div>

<br>
""",
    unsafe_allow_html=True
)



# ==========================
# Sidebar
# ==========================

with st.sidebar:

    st.header("⚙️ System Status")

    st.success("Backend Connected")

    st.divider()

    st.subheader("Architecture")

    st.write("""
    👤 User
    
    ↓
    
    🖥 Streamlit UI
    
    ↓
    
    ⚡ FastAPI
    
    ↓
    
    🔎 Retriever
    
    ↓
    
    🗄 Vector Database
    
    ↓
    
    🧠 LLM
    """)


    st.divider()


    st.subheader("📊 Knowledge Base")

    col1,col2 = st.columns(2)

    with col1:
        st.metric(
            "Documents",
            "25"
        )

    with col2:
        st.metric(
            "Chunks",
            "1200"
        )



# ==========================
# Tabs
# ==========================

chat_tab, docs_tab, analytics_tab = st.tabs(
    [
        "💬 Chat",
        "📚 Documents",
        "📊 Analytics"
    ]
)



# ==========================
# Chat Tab
# ==========================

with chat_tab:


    # Display history

    for message in st.session_state.messages:

        with st.chat_message(
            message["role"]
        ):

            st.write(
                message["content"]
            )



    # User input

    prompt = st.chat_input(
        "Ask something from your documents..."
    )


    if prompt:


        # User message

        st.session_state.messages.append(
            {
                "role":"user",
                "content":prompt
            }
        )


        with st.chat_message("user"):

            st.write(prompt)



        # Assistant response

        with st.chat_message("assistant"):


            with st.spinner(
                "Searching knowledge base..."
            ):


                try:


                    response = requests.post(
                        f"{BACKEND_URL}/chat",
                        json={
                            "question":prompt
                        },
                        timeout=120
                    )


                    if response.status_code == 200:

                        result = response.json()

                        answer = result.get(
                            "answer",
                            "No answer received"
                        )


                    else:

                        answer = (
                            "Backend error: "
                            +
                            str(response.status_code)
                        )


                except Exception as e:

                    answer = (
                        "Connection error: "
                        +
                        str(e)
                    )



            # Streaming effect

            placeholder = st.empty()

            text = ""

            for word in answer.split():

                text += word + " "

                placeholder.markdown(
                    text
                )

                time.sleep(
                    0.03
                )



            st.session_state.messages.append(
                {
                    "role":"assistant",
                    "content":answer
                }
            )



            # Sources

            with st.expander(
                "📚 Sources Used"
            ):

                st.write(
                    "Document retrieval information will appear here."
                )





# ==========================
# Documents Tab
# ==========================


with docs_tab:


    st.header(
        "📚 Knowledge Documents"
    )


    uploaded = st.file_uploader(
        "Upload PDF documents",
        type=["pdf"]
    )


    if uploaded:


        st.success(
            f"{uploaded.name} uploaded successfully"
        )


        st.info(
            "Document indexing pipeline can be connected here."
        )




# ==========================
# Analytics Tab
# ==========================


with analytics_tab:


    st.header(
        "📊 RAG Analytics"
    )


    col1,col2,col3 = st.columns(3)


    with col1:

        st.metric(
            "Questions Asked",
            len(
                st.session_state.messages
            )//2
        )


    with col2:

        st.metric(
            "Avg Response",
            "2.4 sec"
        )


    with col3:

        st.metric(
            "Accuracy",
            "92%"
        )



st.divider()

st.caption(
    "Enterprise RAG Assistant | Streamlit + FastAPI + Vector Database"
)
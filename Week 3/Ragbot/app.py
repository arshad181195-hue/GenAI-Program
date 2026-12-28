import streamlit as st
from chatbot import ask

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Tamil Nadu Government Schemes Assistant",
    page_icon="🏛️",
    layout="wide"
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🏛️ TN Government Schemes")

    st.markdown("""
This chatbot uses Retrieval-Augmented Generation (RAG)
to answer questions from Tamil Nadu Government Schemes.
""")

    st.divider()

    st.subheader("💡 Example Questions")

    st.markdown("""
- What schemes are available for farmers?

- Tell me about UYEGP

- What MSME schemes are available?

- Any subsidy for industries?

- Training schemes for farmers

- Seed subsidy schemes
""")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []
        st.rerun()
st.divider()

search_mode = st.radio(
    "🔍 Search Mode",
    [
        "Vector DB",
        "Knowledge Graph",
        "Hybrid"
    ],
    index=0
)
# --------------------------------------------------
# Main Page
# --------------------------------------------------

st.title("🏛️ Tamil Nadu Government Scheme Assistant")

st.caption("Ask anything about Tamil Nadu Government Schemes")

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# Display Previous Messages
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and "sources" in message:

            with st.expander("📄 Sources"):

                for source in message["sources"]:

                    st.markdown(
                        f"**{source['scheme']}**"
                    )

                    st.markdown(source["url"])

                    st.divider()

# --------------------------------------------------
# Chat Input
# --------------------------------------------------

question = st.chat_input(
    "Ask your question..."
)

if question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching Government Schemes..."):

            response = ask(
    question,
    search_mode
)

        st.markdown(response["answer"])

        with st.expander("📄 Sources"):

            for source in response["sources"]:

                st.markdown(
                    f"**{source['scheme']}**"
                )

                st.markdown(source["url"])

                st.divider()

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response["answer"],
            "sources":response["sources"]
        }
    )
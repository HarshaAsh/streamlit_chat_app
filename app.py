import streamlit as st

from rag import build_retriever_from_pdf, generate_answer


st.set_page_config(page_title="Article reader", page_icon="💬", layout="wide")


def initialize_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hi! I am your chat assistant. Upload a PDF in the sidebar, build the retriever, and ask questions.",
            }
        ]
    if "retriever" not in st.session_state:
        st.session_state.retriever = None
    if "indexed_pdf_name" not in st.session_state:
        st.session_state.indexed_pdf_name = None


def clear_chat() -> None:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Chat cleared. Ask me something new!",
        }
    ]


def clear_retriever() -> None:
    st.session_state.retriever = None
    st.session_state.indexed_pdf_name = None


def render_chat_history() -> None:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def main() -> None:
    initialize_state()

    st.title("💬 Streamlit RAG Chat")
    st.caption("MVP chat UI now, RAG integration later.")

    with st.sidebar:
        st.subheader("Settings")
        use_rag = st.toggle("Use RAG pipeline", value=False)
        uploaded_pdf = st.file_uploader("Upload PDF", type=["pdf"])

        if uploaded_pdf is not None:
            if st.button("Build retriever", use_container_width=True):
                with st.spinner("Reading PDF and creating embeddings..."):
                    st.session_state.retriever = build_retriever_from_pdf(uploaded_pdf.getvalue(), k=3)
                    st.session_state.indexed_pdf_name = uploaded_pdf.name
                st.success(f"Retriever ready for: {uploaded_pdf.name}")

        if st.session_state.indexed_pdf_name:
            st.caption(f"Indexed PDF: {st.session_state.indexed_pdf_name}")

        st.button("Clear retriever", on_click=clear_retriever, use_container_width=True)
        st.button("Clear chat", on_click=clear_chat, use_container_width=True)
        st.info(
            "When RAG is enabled, responses use the uploaded PDF context from the in-memory vector store."
        )

    render_chat_history()

    user_prompt = st.chat_input("Ask anything...")
    if not user_prompt:
        return

    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            assistant_reply = generate_answer(
                user_prompt,
                st.session_state.messages,
                use_rag=use_rag,
                retriever=st.session_state.retriever,
            )
            st.markdown(assistant_reply)

    st.session_state.messages.append({"role": "assistant", "content": assistant_reply})


if __name__ == "__main__":
    main()

import streamlit as st

from utils.document_manager import DocumentManager
from utils.rag_pipeline import RAGPipeline
from utils.session_manager import SessionManager


# ---------------- Page Configuration ---------------- #

st.set_page_config(
    page_title="📄 PDF ChatBot (RAG)",
    page_icon="🤖",
    layout="wide"
)


# ---------------- Initialize ---------------- #

SessionManager.initialize()
DocumentManager.initialize()


# ---------------- Title ---------------- #

st.title("🤖 Intelligent PDF ChatBot")

st.write(
    "Upload a PDF document and ask questions about its contents using Retrieval-Augmented Generation (RAG)."
)



# ---------------- Sidebar ---------------- #

st.sidebar.header("⚙️ Settings")


# Retrieved chunks

k = st.sidebar.slider(
    "Retrieved Chunks",
    min_value=1,
    max_value=10,
    value=3
)



# PDF Upload

uploaded_pdf = st.sidebar.file_uploader(
    "📄 Upload PDF",
    type=["pdf"]
)



# ---------------- Chat Management ---------------- #

st.sidebar.divider()

st.sidebar.subheader("💬 Chat Management")


if st.sidebar.button("💾 Save Chat"):

    file_path = SessionManager.save_chat()

    st.sidebar.success(
        f"Chat saved successfully\n\n{file_path}"
    )



if st.sidebar.button("🗑 Clear Chat"):

    SessionManager.clear()

    st.sidebar.success(
        "Chat history cleared"
    )



# ---------------- RAG Pipeline ---------------- #

pipeline = RAGPipeline()



# ---------------- PDF Processing ---------------- #

if uploaded_pdf:


    if st.sidebar.button("🚀 Process PDF"):


        file_hash = DocumentManager.get_file_hash(
            uploaded_pdf
        )


        if DocumentManager.is_processed(
            file_hash
        ):


            st.sidebar.info(
                "📄 PDF already processed!"
            )


        else:


            with st.spinner(
                "Processing PDF..."
            ):


                pdf_path = DocumentManager.save_document(
                    uploaded_pdf,
                    file_hash
                )


                chunks = pipeline.process_pdf(
                    pdf_path
                )


                DocumentManager.mark_processed(
                    file_hash,
                    uploaded_pdf.name,
                    chunks
                )



            st.sidebar.success(
                f"""
                ✅ PDF Processed Successfully!

                📚 Chunks Created:
                {chunks}
                """
            )



# ---------------- Chat History ---------------- #

st.subheader("💬 Conversation")


for msg in st.session_state.messages:


    with st.chat_message(
        msg["role"]
    ):


        st.markdown(
            msg["content"]
        )



# ---------------- User Question ---------------- #

question = st.chat_input(
    "Ask a question about the uploaded PDF..."
)



if question:


    # Add user message

    SessionManager.add(
        "user",
        question
    )


    with st.chat_message(
        "user"
    ):


        st.markdown(
            question
        )



    # Generate answer

    with st.spinner(
        "🤖 Thinking..."
    ):


        result = pipeline.ask(
            question,
            k
        )



    # Save assistant response

    SessionManager.add(
        "assistant",
        result["answer"]
    )



    # Display response

    with st.chat_message(
        "assistant"
    ):


        st.markdown(
            result["answer"]
        )



        # Retrieved Context

        with st.expander(
            "📌 Retrieved Context"
        ):


            st.write(
                result["context"]
            )



        # Summary

        with st.expander(
            "📄 Document Summary"
        ):


            st.write(
                result["summary"]
            )
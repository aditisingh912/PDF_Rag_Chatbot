import streamlit as st
import tempfile
import os
import hashlib

from src.pdf_loader import load_pdf
from src.text_processor import create_chunks
from src.embeddings import get_embeddings
from src.vector_store import create_vector_store
from src.retriever import create_retriever
from src.llm import get_llm


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="PDF RAG Assistant",
    page_icon="📚",
    layout="wide"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        color: #888888;
        font-size: 16px;
        margin-bottom: 25px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "llm" not in st.session_state:
    st.session_state.llm = None

if "pdf_id" not in st.session_state:
    st.session_state.pdf_id = None

if "pdf_names" not in st.session_state:
    st.session_state.pdf_names = []

if "processed" not in st.session_state:
    st.session_state.processed = False


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("📚 PDF RAG Assistant")

    st.markdown("---")

    st.subheader("📄 Upload PDFs")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    st.markdown("---")

    # New Chat
    if st.button(
        "➕ New Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


    # Clear Chat
    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


    st.markdown("---")


    # Show uploaded PDFs
    if st.session_state.processed:

        st.success(
            f"✅ {len(st.session_state.pdf_names)} PDF(s) Ready"
        )

        for pdf_name in st.session_state.pdf_names:

            st.caption(
                f"📄 {pdf_name}"
            )

    else:

        st.info(
            "Upload one or more PDFs to start chatting."
        )


# =========================================================
# MAIN HEADER
# =========================================================

st.markdown(
    '<div class="main-title">📄 PDF RAG Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Upload multiple PDFs and ask questions about them.'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# PROCESS MULTIPLE PDFs
# =========================================================

if uploaded_files:

    # -----------------------------------------------------
    # Create unique ID based on PDF content
    # -----------------------------------------------------

    pdf_hashes = []

    for file in uploaded_files:

        file_bytes = file.getvalue()

        file_hash = hashlib.md5(
            file_bytes
        ).hexdigest()

        pdf_hashes.append(file_hash)


    current_pdf_id = "|".join(
        sorted(pdf_hashes)
    )


    # -----------------------------------------------------
    # Process only when PDF collection changes
    # -----------------------------------------------------

    if (
        st.session_state.pdf_id
        != current_pdf_id
    ):

        pdf_paths = []

        try:

            with st.spinner(
                "📚 Processing your PDF files..."
            ):

                all_documents = []


                # =================================================
                # PROCESS EACH PDF
                # =================================================

                for uploaded_file in uploaded_files:

                    # Save temporary PDF
                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as tmp_file:

                        file_bytes = (
                            uploaded_file.getvalue()
                        )

                        tmp_file.write(
                            file_bytes
                        )

                        pdf_path = tmp_file.name

                        pdf_paths.append(
                            pdf_path
                        )


                    # ---------------------------------------------
                    # Load PDF
                    # ---------------------------------------------

                    documents = load_pdf(
                        pdf_path
                    )


                    # ---------------------------------------------
                    # Add PDF filename to metadata
                    # ---------------------------------------------

                    for doc in documents:

                        doc.metadata[
                            "source_file"
                        ] = uploaded_file.name


                    # Add documents to combined list
                    all_documents.extend(
                        documents
                    )


                # =================================================
                # CREATE CHUNKS FROM ALL PDFs
                # =================================================

                chunks = create_chunks(
                    all_documents
                )


                # =================================================
                # CREATE EMBEDDINGS
                # =================================================

                embeddings = get_embeddings()


                # =================================================
                # CREATE FAISS VECTOR STORE
                # =================================================

                vector_store = create_vector_store(
                    chunks,
                    embeddings
                )


                # =================================================
                # CREATE RETRIEVER
                # =================================================

                st.session_state.retriever = (
                    create_retriever(
                        vector_store
                    )
                )


                # =================================================
                # LOAD LLM
                # =================================================

                st.session_state.llm = get_llm()


                # =================================================
                # SAVE PDF INFORMATION
                # =================================================

                st.session_state.pdf_id = (
                    current_pdf_id
                )

                st.session_state.pdf_names = [
                    file.name
                    for file in uploaded_files
                ]

                st.session_state.processed = True


                # Clear old conversation
                st.session_state.messages = []


            st.success(
                f"✅ {len(uploaded_files)} PDF(s) "
                "processed successfully!"
            )


        except Exception as e:

            st.error(
                f"❌ Error while processing PDFs: {e}"
            )


        finally:

            # Delete temporary PDF files
            for pdf_path in pdf_paths:

                if os.path.exists(
                    pdf_path
                ):

                    os.unlink(
                        pdf_path
                    )


# =========================================================
# WELCOME MESSAGE
# =========================================================

if not st.session_state.messages:

    st.markdown(
        """
        ### 👋 Welcome!

        Upload one or more PDFs and ask questions about them.

        """
    )


# =========================================================
# DISPLAY CHAT HISTORY
# =========================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


        # ---------------------------------------------
        # Show sources
        # ---------------------------------------------

        if (
            message["role"] == "assistant"
            and "sources" in message
        ):

            sources = message["sources"]


            if sources:

                with st.expander(
                    "📚 View Sources"
                ):

                    for source in sources:

                        st.write(
                            f"📄 {source}"
                        )


# =========================================================
# CHAT INPUT
# =========================================================

question = st.chat_input(
    "Ask a question about your PDF..."
)


# =========================================================
# ANSWER QUESTION
# =========================================================

if question:

    # -----------------------------------------------------
    # Check PDF
    # -----------------------------------------------------

    if not st.session_state.processed:

        st.warning(
            "⚠️ Please upload at least one PDF first."
        )

        st.stop()


    # =====================================================
    # SHOW USER QUESTION
    # =====================================================

    with st.chat_message(
        "user"
    ):

        st.markdown(
            question
        )


    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )


    # =====================================================
    # GENERATE ANSWER
    # =====================================================

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "🔎 Searching your PDFs..."
        ):

            try:

                # -----------------------------------------
                # Retrieve relevant documents
                # -----------------------------------------

                relevant_docs = (
                    st.session_state
                    .retriever
                    .invoke(
                        question
                    )
                )


                # -----------------------------------------
                # Create context
                # -----------------------------------------

                context = "\n\n".join(
                    doc.page_content
                    for doc in relevant_docs
                )


                # -----------------------------------------
                # Collect sources
                # -----------------------------------------

                sources = set()


                for doc in relevant_docs:

                    page = doc.metadata.get(
                        "page"
                    )

                    source_file = doc.metadata.get(
                        "source_file",
                        "Unknown PDF"
                    )


                    if page is not None:

                        sources.add(
                            f"{source_file} — Page {page + 1}"
                        )

                    else:

                        sources.add(
                            source_file
                        )


                # =================================================
                # HUGGING FACE LLM
                # =================================================

                response = (
                    st.session_state
                    .llm
                    .chat
                    .completions
                    .create(

                        model="openai/gpt-oss-120b",

                        messages=[

                            {
                                "role": "system",

                                "content": (
                                    "You are a helpful PDF "
                                    "assistant. Answer the "
                                    "question using only the "
                                    "provided PDF context. "
                                    "Do not make up information. "
                                    "If the answer is not "
                                    "available in the context, "
                                    "say: The information is "
                                    "not available in the "
                                    "uploaded PDF."
                                )
                            },


                            {
                                "role": "user",

                                "content": f"""
Context from PDFs:

{context}


Question:

{question}


Answer clearly and concisely:
"""
                            }

                        ],

                        max_tokens=512,

                        temperature=0.1
                    )
                )


                # =================================================
                # GET ANSWER
                # =================================================

                answer = (
                    response
                    .choices[0]
                    .message
                    .content
                )


                # =================================================
                # DISPLAY ANSWER
                # =================================================

                st.markdown(
                    answer
                )


                # =================================================
                # DISPLAY SOURCES
                # =================================================

                if sources:

                    with st.expander(
                        "📚 View Sources"
                    ):

                        for source in sorted(
                            sources
                        ):

                            st.write(
                                f"📄 {source}"
                            )


                # =================================================
                # SAVE ASSISTANT MESSAGE
                # =================================================

                st.session_state.messages.append(
                    {
                        "role": "assistant",

                        "content": answer,

                        "sources": sorted(
                            sources
                        )
                    }
                )


            except Exception as e:

                error_message = (
                    f"❌ Error: {e}"
                )


                st.error(
                    error_message
                )


                st.session_state.messages.append(
                    {
                        "role": "assistant",

                        "content": error_message,

                        "sources": []
                    }
                )
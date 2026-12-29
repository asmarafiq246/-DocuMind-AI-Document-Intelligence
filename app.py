
import streamlit as st
import hashlib
import json

from utils.pdf_reader import extract_text_from_pdf

from utils.gemini_client import (
    summarize_document,
    answer_document_question,
    extract_invoice_information,
    detect_document_type
)

from utils.chunker import chunk_text
from utils.embedding import generate_embeddings

from utils.vector_store import (
    store_document_chunks,
    search_document
)


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="DocuMind | AI Document Intelligence",
    page_icon="📄",
    layout="wide"
)


# --------------------------------
# MAIN HEADING
# --------------------------------

st.title("📄 DocuMind")

st.subheader(
    "Your AI-Powered Document Intelligence Assistant"
)

st.write(
    "Upload your documents, understand their contents, "
    "summarize important information, and ask questions."
)


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.title("DocuMind")
    st.write("AI Document Assistant")
    st.divider()
    st.info("Upload a PDF to get started.")


# --------------------------------
# PDF UPLOAD SECTION
# --------------------------------

st.header("📂 Upload Your Document")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)


# --------------------------------
# PROCESS UPLOADED PDF
# --------------------------------

if uploaded_file is not None:

    document_id = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    st.success(
        f"Successfully uploaded: {uploaded_file.name}"
    )

    try:

        with st.spinner("Reading and processing your PDF..."):

            # Extract PDF text
            extracted_text = extract_text_from_pdf(
                uploaded_file
            )

            # Check whether PDF contains readable text
            if extracted_text.strip():

                # Divide document into chunks
                text_chunks = chunk_text(extracted_text)

                # Generate embeddings
                embeddings = generate_embeddings(text_chunks)

                # Store chunks in ChromaDB
                stored_count = store_document_chunks(
                    text_chunks,
                    embeddings,
                    document_id
                )

            else:

                text_chunks = []
                stored_count = 0

        # --------------------------------
        # DOCUMENT CONTENT CHECK
        # --------------------------------

        if not extracted_text.strip():

            st.warning(
                "No readable text was found in this PDF. "
                "Please upload a text-based PDF."
            )

        else:

            st.success("PDF text extracted successfully!")

            st.success(
                f"Document processed successfully! "
                f"{stored_count} chunks stored in ChromaDB."
            )

            # --------------------------------
            # DOCUMENT TYPE DETECTION
            # --------------------------------

            st.subheader("🔍 Document Type Detection")

            if st.button("Detect Document Type"):

                with st.spinner("Identifying document type..."):

                    try:

                        document_type = detect_document_type(
                            extracted_text
                        )

                        st.session_state["document_type"] = (
                            document_type
                        )

                    except Exception as e:

                        st.error(
                            f"Error detecting document type: {e}"
                        )

            if st.session_state.get("document_type"):

                st.success(
                    f"Document Type: "
                    f"{st.session_state['document_type']}"
                )

            # --------------------------------
            # AI DOCUMENT SUMMARY
            # --------------------------------

            st.subheader("📝 AI Document Summary")

            if st.button(
                "Generate Summary",
                type="primary"
            ):

                with st.spinner(
                    "DocuMind is analyzing your document..."
                ):

                    try:

                        summary = summarize_document(
                            extracted_text
                        )

                        st.success(
                            "Document summary generated successfully!"
                        )

                        st.markdown(summary)

                    except Exception as e:

                        st.error(
                            f"Error generating summary: {e}"
                        )

            # --------------------------------
            # VIEW EXTRACTED TEXT
            # --------------------------------

            with st.expander(
                "📖 View Extracted Document Text"
            ):

                st.text_area(
                    "Extracted Text",
                    extracted_text,
                    height=400
                )

            # --------------------------------
            # ASK YOUR DOCUMENT
            # --------------------------------

            st.subheader("💬 Ask Your Document")

            user_question = st.text_input(
                "Enter your question:",
                placeholder="e.g. What departments are available?"
            )

            if st.button("Ask Question"):

                if user_question.strip():

                    with st.spinner(
                        "Searching your document..."
                    ):

                        try:

                            # Generate question embedding
                            question_embedding = generate_embeddings([
                                {"text": user_question}
                            ])[0]

                            # Search document chunks
                            search_results = search_document(
                                question_embedding,
                                document_id
                            )

                            if search_results:

                                retrieved_chunks = []

                                for doc, metadata in zip(
                                    search_results["documents"][0],
                                    search_results["metadatas"][0]
                                ):

                                    retrieved_chunks.append({
                                        "text": doc,
                                        "page": metadata["page"]
                                    })

                                # Generate AI answer
                                answer = answer_document_question(
                                    user_question,
                                    retrieved_chunks
                                )

                                st.subheader(
                                    "🤖 DocuMind's Answer"
                                )

                                st.markdown(answer)

                            else:

                                st.warning(
                                    "No relevant information found "
                                    "in this document."
                                )

                        except Exception as e:

                            st.error(
                                f"Error answering your question: {e}"
                            )

                else:

                    st.warning(
                        "Please enter a question first."
                    )

            # --------------------------------
            # INVOICE INFORMATION EXTRACTION
            # --------------------------------

            if st.session_state.get("document_type") == "Invoice":

                st.subheader(
                    "📊 Extract Invoice Information"
                )

                if st.button("Extract Invoice Details"):

                    with st.spinner(
                        "Extracting invoice information..."
                    ):

                        try:

                            # Ask Gemini to extract invoice details
                            invoice_response = extract_invoice_information(
                                extracted_text
                            )

                            # Convert JSON response into Python data
                            invoice_data = json.loads(
                                invoice_response
                            )

                            st.success(
                                "Invoice information extracted successfully!"
                            )

                            # Display structured invoice information
                            st.markdown("### 📋 Invoice Details")

                            col1, col2 = st.columns(2)

                            with col1:

                                st.write("**Supplier Name**")
                                st.info(
                                    invoice_data.get(
                                        "supplier_name",
                                        "Not found"
                                    )
                                )

                                st.write("**Invoice Number**")
                                st.info(
                                    invoice_data.get(
                                        "invoice_number",
                                        "Not found"
                                    )
                                )

                                st.write("**Invoice Date**")
                                st.info(
                                    invoice_data.get(
                                        "invoice_date",
                                        "Not found"
                                    )
                                )

                                st.write("**Subtotal**")
                                st.info(
                                    invoice_data.get(
                                        "subtotal",
                                        "Not found"
                                    )
                                )

                                st.write("**Payment Status**")
                                st.info(
                                    invoice_data.get(
                                        "payment_status",
                                        "Not found"
                                    )
                                )

                            with col2:

                                st.write("**Customer Name**")
                                st.info(
                                    invoice_data.get(
                                        "customer_name",
                                        "Not found"
                                    )
                                )

                                st.write("**Due Date**")
                                st.info(
                                    invoice_data.get(
                                        "due_date",
                                        "Not found"
                                    )
                                )

                                st.write("**Tax**")
                                st.info(
                                    invoice_data.get(
                                        "tax",
                                        "Not found"
                                    )
                                )

                            st.divider()

                            st.subheader("💰 Grand Total")

                            st.metric(
                                label="Invoice Total",
                                value=invoice_data.get(
                                    "grand_total",
                                    "Not found"
                                )
                            )

                        except json.JSONDecodeError:

                            st.error(
                                "Gemini returned an invalid JSON response. "
                                "Please try again."
                            )

                        except Exception as e:

                            st.error(
                                f"Error extracting invoice information: {e}"
                            )

    # --------------------------------
    # GENERAL PDF PROCESSING ERROR
    # --------------------------------

    except Exception as e:

        st.error(
            f"Error processing your PDF document: {e}"
        )

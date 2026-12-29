
import os

from dotenv import load_dotenv
from google import genai


# Load environment variables
load_dotenv()

# Read Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Please check your .env file."
    )

client = genai.Client(api_key=api_key)


def generate_response(prompt):
    """
    Send a prompt to Gemini and return its response.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


def summarize_document(document_text):
    """
    Generate a structured summary of an uploaded document.
    """

    prompt = f"""
    You are DocuMind, an intelligent document analysis assistant.

    Analyze the following document and create a clear summary.

    Follow this structure:

    1. Document Overview
    2. Main Purpose
    3. Important Information
    4. Key Points
    5. Final Summary

    Important instructions:
    - Use simple, professional language.
    - Include only information found in the document.
    - Do not invent facts or details.
    - Preserve important names, dates, and numbers.

    DOCUMENT CONTENT:

    {document_text}
    """

    return generate_response(prompt)

def answer_document_question(question, retrieved_chunks):
    """
    Answer a question using retrieved document information.
    """

    context = ""

    for chunk in retrieved_chunks:

        context += (
            f"\nSource Page: {chunk['page']}\n"
            f"Document Text: {chunk['text']}\n"
        )

    prompt = f"""
    You are DocuMind, an intelligent document assistant.

    Answer the user's question using ONLY the provided document context.

    Instructions:
    - Give clear and simple answers.
    - Do not invent information.
    - If the answer is not available, say:
      "I could not find this information in the uploaded document."
    - Mention the source page number in your answer.

    DOCUMENT CONTEXT:

    {context}

    USER QUESTION:

    {question}
    """

    return generate_response(prompt)


def extract_invoice_information(document_text):
    """
    Extract important business information from an invoice.
    """

    prompt = f"""
    You are DocuMind, an intelligent business document assistant.

    Extract the following information from the invoice:

    1. Supplier Name
    2. Customer Name
    3. Invoice Number
    4. Invoice Date
    5. Due Date
    6. Subtotal
    7. Tax
    8. Grand Total
    9. Payment Status

    Return the information in valid JSON format using these keys:

    {{
        "supplier_name": "",
        "customer_name": "",
        "invoice_number": "",
        "invoice_date": "",
        "due_date": "",
        "subtotal": "",
        "tax": "",
        "grand_total": "",
        "payment_status": ""
    }}

    Important instructions:
    - Use only information found in the document.
    - Do not invent or estimate missing information.
    - If information is missing, use "Not found".
    - Return only valid JSON without Markdown formatting.

    INVOICE CONTENT:

    {document_text}
    """

    return generate_response(prompt)

def detect_document_type(document_text):
    """
    Automatically identify the type of uploaded document.
    """

    prompt = f"""
    You are DocuMind, an intelligent document classification assistant.

    Analyze the document and identify its type.

    Choose ONLY one of these categories:
    - Invoice
    - Contract
    - Resume
    - Business Report
    - General Document

    Rules:
    - Examine the document content carefully.
    - Choose the most appropriate category.
    - Do not invent information.
    - Return only the category name.
    
    DOCUMENT CONTENT:

    {document_text[:5000]}
    """

    return generate_response(prompt).strip()




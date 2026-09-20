# 📄 PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) based chatbot that allows users to upload PDF documents and ask questions about their content.

The application extracts text from the uploaded PDF, splits it into smaller chunks, converts the chunks into embeddings, stores them in a FAISS vector database, retrieves the most relevant information, and uses an LLM to generate accurate answers based on the document.

## 🚀 Features

* 📤 Upload PDF documents
* 📖 Extract text from PDF files
* ✂️ Split documents into smaller chunks
* 🔢 Generate vector embeddings
* 🗄️ Store embeddings using FAISS
* 🔍 Semantic similarity-based document retrieval
* 🤖 LLM-based question answering
* 📚 Display source pages used for the answer
* 🖥️ Simple Streamlit user interface

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **LangChain**
* **PyPDF**
* **Hugging Face Embeddings**
* **FAISS**
* **Google Gemini / LLM**
* **Sentence Transformers**

## 🏗️ Project Architecture

```text
PDF Upload
    ↓
PDF Text Extraction
    ↓
Text Chunking
    ↓
Embedding Generation
    ↓
FAISS Vector Database
    ↓
Similarity Search / Retriever
    ↓
Relevant Document Chunks
    ↓
RAG Prompt
    ↓
LLM
    ↓
Generated Answer
    ↓
Source Pages
```

## 📂 Project Structure

```text
pdf-rag-chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── pdf_loader.py
│   ├── text_processor.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── prompt.py
│   └── llm.py
│
└── data/
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd pdf-rag-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Ubuntu/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root:

```text
GOOGLE_API_KEY=your_google_api_key
```

Do not upload the `.env` file to GitHub.

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

## 💬 How to Use

1. Open the PDF RAG Chatbot.
2. Upload a PDF document.
3. Wait for the document to be processed.
4. Enter a question related to the PDF.
5. The system retrieves relevant information from the document.
6. The LLM generates an answer using the retrieved context.
7. Relevant source pages are displayed.

## 🧠 How RAG Works

This project uses **Retrieval-Augmented Generation (RAG)**.

Instead of directly asking the LLM a question, the application first searches the uploaded document for relevant information.

The retrieved information is then provided to the LLM as context.

```text
User Question
      ↓
Retriever
      ↓
Relevant PDF Chunks
      ↓
Context + Question
      ↓
LLM
      ↓
Final Answer
```

This helps the chatbot answer questions using the content of the uploaded document.

## 📌 Example

**User uploads:** `Machine_Learning.pdf`

**Question:**

```text
What is overfitting?
```

**Chatbot:**

```text
Overfitting occurs when a machine learning model learns the
training data too closely and performs poorly on unseen data.
```

**Source:**

```text
📄 Page 12
```

## 🎯 Future Improvements

* Support multiple PDF documents
* Add chat history
* Add document-specific conversations
* Improve source citation
* Add PDF preview
* Add conversational memory
* Deploy the application using Docker
* Deploy on Streamlit Cloud

## 📚 Learning Outcomes

Through this project, I worked with:

* Retrieval-Augmented Generation (RAG)
* Large Language Models (LLMs)
* Vector embeddings
* Semantic search
* FAISS vector databases
* LangChain
* PDF document processing
* Streamlit application development

## 👩‍💻 Author

**Aditi Singh**

B.Tech CSE (IoT)
ABES Institute of Technology, Ghaziabad

# 🤖 AI Document Assistant

A powerful RAG (Retrieval-Augmented Generation) chatbot that allows you to upload PDF documents and chat with them using advanced AI. Built with Streamlit, Groq AI, ChromaDB, and LangChain.

## 🚀 Features

- **📄 PDF Processing**: Automatic text extraction and intelligent chunking
- **🧠 AI-Powered Chat**: Natural language conversations with your documents
- **🗄️ Local Vector Database**: ChromaDB for fast and secure document storage
- **📖 Source Citations**: See exactly where answers come from
- **💾 Data Persistence**: Documents and conversations persist between sessions
- **🔒 Privacy-Focused**: All data stored locally, no external dependencies
- **🎨 Professional UI**: Modern, responsive design with intuitive interface

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **LLM**: Groq AI (Llama-3-70B)
- **Vector Database**: ChromaDB
- **Embeddings**: SentenceTransformers (all-mpnet-base-v2)
- **Framework**: LangChain
- **PDF Processing**: PyPDF2

## 📋 Prerequisites

- Python 3.8 or higher
- Groq API key
- Git (for cloning)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Expleo_assignment
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Create a `.env` file in the project root:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Get Groq API Key
1. Visit [Groq Console](https://console.groq.com/)
2. Sign up or log in
3. Create an API key
4. Add it to your `.env` file

## 🎯 Usage

### 1. Start the Application
```bash
streamlit run app.py
```

### 2. Upload a Document
- Use the sidebar to upload any PDF document
- The app will automatically process and index the document
- Progress indicators show extraction, chunking, and embedding steps

### 3. Start Chatting
- Type questions in the chat input
- Get AI-powered answers based on your document
- View source citations to see where answers come from

### 4. Example Questions
- "Summarize this document"
- "What are the main topics discussed?"
- "What are the key findings?"
- "Explain the methodology used"
- "What are the conclusions?"
- "What recommendations are provided?"

## 📁 Project Structure

```
Expleo_assignment/
├── app.py                 # Main Streamlit application
├── rag_chain.py          # RAG logic and AI integration
├── pdf_utils.py          # PDF processing utilities
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (create this)
├── README.md            # This file
├── chroma_db/           # Local vector database (auto-created)
└── venv/                # Virtual environment
```

## 🔧 Configuration

### Environment Variables
- `GROQ_API_KEY`: Your Groq API key for LLM access

### Customization Options
- **Embedding Model**: Change in `rag_chain.py` (default: all-mpnet-base-v2)
- **Chunk Size**: Modify in `pdf_utils.py` (default: 1000 characters)
- **Retrieval Count**: Adjust in `rag_chain.py` (default: 5 chunks)
- **LLM Model**: Change in `rag_chain.py` (default: llama3-70b-8192)

## 🎨 UI Features

### Professional Design
- Gradient header with modern styling
- Card-based layout with shadows
- Responsive design for all screen sizes
- Intuitive sidebar navigation

### User Experience
- Automatic document processing
- Real-time progress indicators
- Chat history persistence
- Source citation expanders
- Error handling with user-friendly messages

### Database Management
- Clear database button
- Reset chat functionality
- File information display
- Automatic data persistence

## 🔍 How It Works

### 1. Document Processing
1. **Text Extraction**: PDF text is extracted using PyPDF2
2. **Chunking**: Text is split into manageable chunks (1000 chars with 200 char overlap)
3. **Embedding**: Chunks are converted to vectors using SentenceTransformers
4. **Storage**: Vectors are stored in ChromaDB for fast retrieval

### 2. Question Answering
1. **Query Processing**: User question is converted to embedding
2. **Retrieval**: Most relevant chunks are retrieved from ChromaDB
3. **Context Building**: Retrieved chunks are combined into context
4. **AI Generation**: Groq AI generates answer based on context
5. **Response**: Answer and sources are displayed to user

## 🚀 Performance

- **Fast Processing**: Optimized for documents up to 200 pages
- **Efficient Retrieval**: ChromaDB provides sub-second query times
- **Quality Embeddings**: all-mpnet-base-v2 model for high accuracy
- **Local Storage**: No external API calls for document storage

## 🔒 Privacy & Security

- **Local Storage**: All documents and embeddings stored locally
- **No External Dependencies**: ChromaDB runs entirely on your machine
- **API Security**: Only Groq API key required for LLM access
- **Data Control**: Full control over your data and processing

## 🛠️ Development

### Adding New Features
1. **New Embedding Models**: Modify `get_embeddings()` in `rag_chain.py`
2. **Different LLMs**: Update `groq_chat()` function
3. **UI Enhancements**: Modify `app.py` with new Streamlit components
4. **PDF Processing**: Extend `pdf_utils.py` for different file types

### Debugging
- Check console output for error messages
- Verify API key in `.env` file
- Ensure all dependencies are installed
- Check ChromaDB directory permissions

## 📊 Supported File Types

- **PDF**: Primary supported format
- **Text Extraction**: Works with most PDF types
- **Large Documents**: Optimized for 100-200 page documents

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- **Groq AI** for fast LLM inference
- **ChromaDB** for local vector storage
- **LangChain** for RAG framework
- **Streamlit** for the web interface
- **SentenceTransformers** for embeddings

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the code comments
3. Open an issue on GitHub

## 🔄 Updates

Stay updated with the latest features and improvements by:
- Watching the repository
- Checking release notes
- Following the development branch

---

**Built with ❤️ using modern AI technologies** 
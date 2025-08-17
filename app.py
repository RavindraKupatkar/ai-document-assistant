import streamlit as st
from pdf_utils import load_pdf, chunk_text
from rag_chain import store_embeddings, get_retriever, answer_question_with_context, clear_database

# Page configuration
st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .chat-container {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    .sidebar-section {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown("""
<div class="main-header">
    <h1>🤖 AI Document Assistant</h1>
    <p>Upload any PDF and chat with your documents using advanced AI</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "retriever" not in st.session_state:
    st.session_state.retriever = None
if "pdf_processed" not in st.session_state:
    st.session_state.pdf_processed = False
if "current_pdf_name" not in st.session_state:
    st.session_state.current_pdf_name = None

# Sidebar
with st.sidebar:
    st.markdown("### 📄 Document Management")
    
    # File upload with better styling
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
        help="Upload any PDF document to start chatting"
    )
    
    if uploaded_file:
        # Show file info
        st.markdown(f"""
        <div class="sidebar-section">
            <h4>📋 File Information</h4>
            <p><strong>Name:</strong> {uploaded_file.name}</p>
            <p><strong>Size:</strong> {uploaded_file.size / 1024:.1f} KB</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Auto-process the PDF
        if st.session_state.current_pdf_name != uploaded_file.name:
            with st.spinner("🔄 Processing your document..."):
                # Step 1: Extract text
                progress_bar = st.progress(0)
                st.text("📖 Extracting text from PDF...")
                text = load_pdf(uploaded_file)
                progress_bar.progress(33)
                
                # Step 2: Chunk text
                st.text("✂️ Splitting into chunks...")
                chunks = chunk_text(text)
                progress_bar.progress(66)
                
                # Step 3: Generate embeddings and store
                st.text("🧠 Creating embeddings...")
                store_embeddings(chunks)
                progress_bar.progress(100)
                
                # Success message
                st.success(f"✅ Document processed successfully!")
                st.info(f"📊 Created {len(chunks)} text chunks")
                
                # Update session state
                st.session_state.retriever = get_retriever()
                st.session_state.pdf_processed = True
                st.session_state.current_pdf_name = uploaded_file.name
                st.session_state.messages = []  # Clear previous chat
                
                st.rerun()
    
    # Database management
    st.markdown("### 🗄️ Database")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🗑️ Clear DB", help="Remove all stored documents"):
            clear_database()
            st.session_state.messages = []
            st.session_state.pdf_processed = False
            st.session_state.retriever = None
            st.session_state.current_pdf_name = None
            st.success("✅ Database cleared!")
            st.rerun()
    
    with col2:
        if st.button("🔄 Reset Chat", help="Clear chat history"):
            st.session_state.messages = []
            st.success("✅ Chat cleared!")
            st.rerun()

# Main content area
if st.session_state.pdf_processed and st.session_state.retriever:
    # Chat interface
    st.markdown("### 💬 Chat Interface")
    
    # Quick actions section commented out
    # st.markdown("**🚀 Quick Actions:**")
    # col1, col2, col3, col4 = st.columns(4)
    # 
    # with col1:
    #     if st.button("📋 Summarize", help="Get a comprehensive summary"):
    #         st.session_state.messages.append({"role": "user", "content": "Provide a comprehensive summary of this document, including main points, key findings, and conclusions."})
    #         st.rerun()
    # 
    # with col2:
    #     if st.button("🔍 Main Topics", help="Identify main themes"):
    #         st.session_state.messages.append({"role": "user", "content": "What are the main topics, themes, and subjects discussed in this document?"})
    #         st.rerun()
    # 
    # with col3:
    #     if st.button("📊 Key Findings", help="Extract key findings"):
    #         st.session_state.messages.append({"role": "user", "content": "What are the key findings, results, and conclusions mentioned in this document?"})
    #         st.rerun()
    # 
    # with col4:
    #     if st.button("💡 Insights", help="Get insights and analysis"):
    #         st.session_state.messages.append({"role": "user", "content": "What are the most important insights, implications, and takeaways from this document?"})
    #         st.rerun()
    # 
    # st.divider()
    
    # Chat messages
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask anything about your document..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Analyzing your document..."):
                try:
                    answer, docs = answer_question_with_context(prompt, st.session_state.retriever)
                    
                    # Display answer
                    st.markdown(answer)
                    
                    # Show sources
                    if docs:
                        with st.expander(f"📖 View Sources ({len(docs)} found)"):
                            for i, doc in enumerate(docs, 1):
                                st.markdown(f"**Source {i}:**")
                                st.text(doc.page_content[:300] + "..." if len(doc.page_content) > 300 else doc.page_content)
                                st.divider()
                    
                    # Add to chat history
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.session_state.messages.append({"role": "assistant", "content": f"Sorry, I encountered an error: {str(e)}"})

else:
    # Welcome screen
    st.markdown("""
    <div class="feature-card">
        <h3>🎯 How It Works</h3>
        <ol>
            <li><strong>Upload:</strong> Simply upload any PDF document using the sidebar</li>
            <li><strong>Process:</strong> Our AI automatically extracts and processes the content</li>
            <li><strong>Chat:</strong> Ask questions and get intelligent answers from your document</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    # Features
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>🚀 Key Features</h4>
            <ul>
                <li>📄 PDF text extraction</li>
                <li>🧠 AI-powered understanding</li>
                <li>💬 Natural language chat</li>
                <li>📖 Source citations</li>
                <li>💾 Local data storage</li>
                <li>🔒 Privacy-focused</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>💡 Example Questions</h4>
            <ul>
                <li>"Summarize the main points"</li>
                <li>"What are the key findings?"</li>
                <li>"Explain the methodology"</li>
                <li>"What are the conclusions?"</li>
                <li>"Compare different approaches"</li>
                <li>"What are the recommendations?"</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Get started section
    st.markdown("""
    <div class="feature-card">
        <h3>🚀 Get Started</h3>
        <p>Ready to explore your documents? Upload a PDF using the sidebar and start chatting with your AI assistant!</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🤖 Powered by Groq AI • 🗄️ ChromaDB • 🔗 LangChain • 🎨 Streamlit</p>
</div>
""", unsafe_allow_html=True) 
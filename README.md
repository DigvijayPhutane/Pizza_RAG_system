# Pizza RAG System

A sophisticated Retrieval-Augmented Generation (RAG) based chatbot system for pizza ordering, featuring natural language processing, vector search, and WhatsApp integration for seamless customer interactions.

## Features

- **Intelligent Chatbot**: Powered by LangChain and Groq LLM for natural conversation handling
- **Menu Knowledge Base**: RAG system using Qdrant vector database for menu information retrieval
- **Intent Classification**: Automatic detection of order requests vs general inquiries
- **Order Management**: Step-by-step order processing with validation
- **WhatsApp Integration**: Automated order notifications via Twilio
- **Document Upload**: Dynamic menu updates through PDF/DOCX file ingestion
- **Web Interface**: User-friendly chat interface served via FastAPI
- **Session Management**: Persistent conversation state across interactions

## Prerequisites

- Python 3.8+
- API Keys for:
  - Groq (LLM service)
  - Qdrant (Vector database)
  - Twilio (WhatsApp messaging)
  - Hugging Face (Embeddings)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/DigvijayPhutane/Pizza_RAG_system.git
   cd Pizza_RAG_system
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory with the following variables:
   ```env
   GROQ_API_KEY=your_groq_api_key
   GROQ_MODEL=llama3-8b-8192
   QDRANT_API_KEY=your_qdrant_api_key
   QDRANT_URL=your_qdrant_url
   QDRANT_COLLECTION_NAME=pizza_menu
   TWILLIO_ACCOUNT_SID=your_twilio_account_sid
   TWILLIO_AUTH_TOKEN=your_twilio_auth_token
   TWILLIO_WHATSAPP_NUMBER=your_twilio_whatsapp_number
   HF_TOKEN=your_hugging_face_token
   ```

## Configuration

The system configuration is managed through `config.py`, which loads environment variables from the `.env` file. Key configuration options include:

- **LLM Settings**: Groq model selection and API key
- **Vector Database**: Qdrant connection parameters
- **Messaging**: Twilio credentials for WhatsApp integration
- **Embeddings**: Hugging Face token for sentence transformers

## Usage

1. **Ingest menu data:**
   ```bash
   python ingest.py
   ```
   Or upload documents via the web interface at `/upload`

2. **Start the server:**
   ```bash
   uvicorn app:app --reload
   ```

3. **Access the web interface:**
   Open `http://localhost:8000` in your browser

4. **Interact with the chatbot:**
   - Start a conversation to place an order
   - The system will guide you through name, pizza selection, size, toppings, quantity, address, and phone
   - Orders are confirmed and sent via WhatsApp

## API Endpoints

- `GET /`: Serves the main chat interface
- `POST /upload`: Upload and ingest menu documents (PDF/DOCX)
- `POST /chat`: Send chat messages and receive responses

### Chat Request Format:
```json
{
  "session_id": "unique_session_id",
  "message": "I want to order a pizza"
}
```

## Architecture

The system is built with a modular architecture:

- **app.py**: FastAPI web server and main endpoints
- **chatbot.py**: Core chatbot logic using LangChain
- **services/**: Specialized services for different functionalities
  - `embeddings.py`: Text embedding generation
  - `intent_classifier.py`: Order intent detection
  - `llm.py`: LLM interaction wrapper
  - `order_manager.py`: Order processing workflow
  - `parser.py`: Response parsing utilities
  - `session_store.py`: Conversation state management
  - `vector_store.py`: Vector database operations
  - `whatsapp.py`: WhatsApp messaging integration
- **utils/**: Utility functions for document processing
- **prompts/**: System prompts and templates
- **data/**: Storage for uploaded documents
- **template/**: HTML templates for web interface

## Data Ingestion

The system supports dynamic menu updates through document upload:

1. Upload PDF or DOCX files containing menu information
2. Documents are processed and chunked
3. Text is embedded using sentence transformers
4. Vectors are stored in Qdrant for retrieval

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please open an issue on the GitHub repository.

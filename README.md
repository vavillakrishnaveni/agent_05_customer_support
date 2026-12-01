# AI-Powered Multi-Agent Customer Support & Ticket Resolution System

## Overview
An AI-powered customer support backend that automates ticket classification, knowledge retrieval, and customer response generation using multiple specialized agents.

The system uses Google's Gemini API for intelligent processing, TF-IDF and cosine similarity for knowledge retrieval, SQLite for ticket persistence, and FastAPI for REST API integration.

## Key Features

- **Ticket Classification:** Automatically identifies ticket category, priority, intent, and sentiment.
- **Knowledge Retrieval:** Retrieves relevant information from billing, technical, and account support documents using TF-IDF and cosine similarity.
- **AI Response Generation:** Generates professional customer support responses using Gemini.
- **Offline Fallback:** Provides rule-based classification and response generation when AI services are unavailable.
- **Ticket Management:** Stores tickets and manages their status using SQLite.
- **Multi-Agent Coordination:** Coordinates classification, retrieval, response generation, and ticket storage.
- **REST API:** Provides endpoints through FastAPI.
- **API Documentation:** Interactive API testing through Swagger UI.

## Technology Stack

- Python
- Google Gemini API
- Scikit-learn
- TF-IDF
- Cosine Similarity
- SQLite
- FastAPI
- Pydantic
- Uvicorn

## Architecture

Customer Ticket → Ticket Classifier → Knowledge Retrieval Agent → Response Generation Agent → Support Coordinator → SQLite Database

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tickets` | Create and process a ticket |
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{ticket_id}` | Retrieve a specific ticket |
| PATCH | `/tickets/{ticket_id}/status` | Update ticket status |
| GET | `/health` | Check API health |

## Installation

1. Clone the repository.
2. Navigate to `agent_05_customer_support`.
3. Create and activate a virtual environment.
4. Install dependencies.
5. Configure your Gemini API key in `.env`.

```bash
python -m venv venv
```

Windows CMD:

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload
```

Open Swagger UI:

`http://127.0.0.1:8000/docs`

## Environment Variables

Create a `.env` file using `.env.example` as a template.

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit your actual API key.

## Future Improvements

- Frontend support dashboard
- Customer authentication
- Advanced document chunking and retrieval
- Ticket analytics and reporting
- Human-in-the-loop escalation
- Production database integration

## Project Status
Vavilla Krishnaveni

Core multi-agent workflow and REST API successfully tested locally, including ticket creation, retrieval, and status updates.

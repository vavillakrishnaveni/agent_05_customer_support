
from contextlib import asynccontextmanager
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agents.gemini_service import GeminiService
from agents.classifier import TicketClassifier
from agents.knowledge_retriever import KnowledgeRetriever
from agents.response_generator import ResponseGenerator
from agents.support_coordinator import SupportCoordinator

from database.db import initialize_database
from database.ticket_manager import TicketManager


load_dotenv()

coordinator = None
ticket_manager = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global coordinator, ticket_manager

    initialize_database()

    gemini = GeminiService()
    classifier = TicketClassifier(gemini)
    retriever = KnowledgeRetriever()
    response_generator = ResponseGenerator(gemini)
    ticket_manager = TicketManager()

    coordinator = SupportCoordinator(
        classifier,
        retriever,
        response_generator,
        ticket_manager
    )

    print("Customer Support AI System is ready!")

    yield


app = FastAPI(
    title="AI Customer Support & Ticket Resolution System",
    description="An AI-powered multi-agent customer support backend.",
    version="1.0.0",
    lifespan=lifespan
)


class TicketRequest(BaseModel):
    customer_message: str = Field(
        min_length=5,
        max_length=5000
    )


class StatusUpdate(BaseModel):
    status: Literal["Open", "Resolved", "Escalated"]


@app.get("/")
def home():
    return {
        "message": "AI Customer Support System is running",
        "docs": "/docs"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/tickets", status_code=201)
def create_ticket(request: TicketRequest):

    try:
        result = coordinator.process_ticket(
            request.customer_message
        )
        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Ticket processing failed. Please try again."
        )


@app.get("/tickets")
def get_all_tickets():
    return ticket_manager.get_all_tickets()


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):

    ticket = ticket_manager.get_ticket(ticket_id)

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found."
        )

    return ticket


@app.patch("/tickets/{ticket_id}/status")
def update_ticket_status(
    ticket_id: int,
    request: StatusUpdate
):

    updated = ticket_manager.update_status(
        ticket_id,
        request.status
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found."
        )

    return {
        "ticket_id": ticket_id,
        "status": request.status,
        "message": "Ticket status updated successfully."
    }

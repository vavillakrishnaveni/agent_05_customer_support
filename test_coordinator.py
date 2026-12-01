
from dotenv import load_dotenv

from agents.gemini_service import GeminiService
from agents.classifier import TicketClassifier
from agents.knowledge_retriever import KnowledgeRetriever
from agents.response_generator import ResponseGenerator
from agents.support_coordinator import SupportCoordinator

from database.db import initialize_database
from database.ticket_manager import TicketManager

load_dotenv()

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

message = input("\nEnter customer support issue: ")

result = coordinator.process_ticket(message)

print("\n========== FINAL SUPPORT TICKET ==========")
print("Ticket ID:", result["ticket_id"])
print("Category:", result["classification"]["category"])
print("Priority:", result["classification"]["priority"])
print("Sentiment:", result["classification"]["sentiment"])
print("Mode:", result["mode"])
print("Status:", result["status"])
print("\nAI RESPONSE:\n")
print(result["response"])
print("\nKnowledge Sources:", ", ".join(result["sources"]))
print("==========================================")

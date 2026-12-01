
from dotenv import load_dotenv

from agents.gemini_service import GeminiService
from agents.classifier import TicketClassifier
from agents.knowledge_retriever import KnowledgeRetriever
from agents.response_generator import ResponseGenerator

load_dotenv()

ticket = """
I purchased a subscription, but my payment was deducted twice.
My account is still showing as unpaid.
Please resolve this immediately.
"""

# Initialize agents
gemini = GeminiService()
classifier = TicketClassifier(gemini)
retriever = KnowledgeRetriever()
generator = ResponseGenerator(gemini)

# Step 1: Classify ticket
classification = classifier.classify(ticket)

# Step 2: Retrieve relevant knowledge
knowledge = retriever.search(ticket, top_k=2)

# Step 3: Generate customer response
result = generator.generate_response(
    ticket,
    classification,
    knowledge
)

print("\n========== GENERATED SUPPORT RESPONSE ==========")
print(result["response"])

print("\nMode:", result["mode"])
print("Knowledge Sources:", ", ".join(result["sources"]))
print("================================================")

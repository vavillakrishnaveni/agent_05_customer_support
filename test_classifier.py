
from dotenv import load_dotenv

from agents.gemini_service import GeminiService
from agents.classifier import TicketClassifier

load_dotenv()

service = GeminiService()
classifier = TicketClassifier(service)

message = """
I purchased a subscription, but my payment was deducted twice.
My account is still showing as unpaid.
Please resolve this immediately.
"""

result = classifier.classify(message)

print("\n========== TICKET CLASSIFICATION ==========")

for key, value in result.items():
    print(f"{key.upper():12}: {value}")

print("===========================================")
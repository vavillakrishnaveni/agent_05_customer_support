from database.db import initialize_database
from database.ticket_manager import TicketManager

initialize_database()

manager = TicketManager()

sample_ticket = """
My subscription payment was deducted twice,
but my account still shows unpaid.
"""

classification = {
    "category": "Billing",
    "priority": "High",
    "intent": "Duplicate payment",
    "sentiment": "Urgent"
}

result = {
    "response": "Please provide your transaction IDs and payment dates.",
    "mode": "live"
}

ticket_id = manager.create_ticket(
    sample_ticket,
    classification,
    result
)

print("\nTicket created:", ticket_id)

ticket = manager.get_ticket(ticket_id)

print("\n========== SAVED TICKET ==========")
for key, value in ticket.items():
    print(f"{key}: {value}")

print("\n=================================")
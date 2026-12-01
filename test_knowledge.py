
from agents.knowledge_retriever import KnowledgeRetriever


retriever = KnowledgeRetriever()

query = """
My subscription payment was deducted twice,
but my account still shows unpaid.
"""

results = retriever.search(query, top_k=2)

print("\n========== KNOWLEDGE RETRIEVAL ==========")

for index, result in enumerate(results, start=1):

    print(f"\nRESULT {index}")
    print("Source:", result["source"])
    print("Similarity:", result["similarity"])
    print("\nRelevant Information:")
    print(result["content"])

print("\n=========================================")

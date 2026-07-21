# LLM-Powered Structured Insight & Retrieval Feature

## 1. Tooling & Architecture Choices

| Component | Named Tool / Model | Selection Justification |
| :--- | :--- | :--- |
| LLM Provider | `gemini-2.5-flash` (Google GenAI) | High reasoning throughput, robust structured JSON schema enforcement, and keyless access via Google AI Studio tier. |
| Embedding Model | `sentence-transformers/all-MiniLM-L6-v2` | Open-source, fast local CPU inference (384-dimensional embeddings) requiring zero API keys or operational cost. |
| Vector Store | `ChromaDB` (In-Memory) | Lightweight, zero-config vector database ideal for rapid prototyping and clean programmatic retrieval. |

---

## 2. Task 1: Schema Validation & Error Handling

### Validation Failure Handling Demonstration
The extraction pipeline uses Pydantic schema validation to guarantee clean downstream data ingest.

Hardcoded Malformed Test Fixture:
```json
{
  "ticket_id": "TCK-ERR-99",
  "category": "billing", 
  "urgency": "SUPER_HIGH",
  "sentiment": "Angry",
  "summary": "Malformed test payload",
  "action_item": "Escalate to admin"
}

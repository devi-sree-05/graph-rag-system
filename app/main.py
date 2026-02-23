from fastapi import FastAPI
from pydantic import BaseModel
from app.ingestion.entity_extractor import extract_entities_relations
from app.llm.generator import generate_answer

app = FastAPI()

class QueryRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_question(request: QueryRequest):
    question = request.question

    # 1️⃣ Extract entities from question
    entities, _ = extract_entities_relations(question)

    # 2️⃣ TEMP: Create dummy context
    context = f"Extracted entities: {entities}"

    # 3️⃣ Send to LLM
    answer = generate_answer(context, question)

    return {"answer": answer}
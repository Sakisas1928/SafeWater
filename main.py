from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import sqlite3
import numpy as np
from sentence_transformers import SentenceTransformer
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import faiss
import json

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")


EMBED_MODEL = "all-MiniLM-L6-v2"
encoder = SentenceTransformer(EMBED_MODEL)
EMB_DIM = encoder.get_sentence_embedding_dimension()
faiss_index = faiss.IndexFlatIP(EMB_DIM)
docs = []  


conn = sqlite3.connect("database.db")
cursor = conn.cursor()
cursor.execute("SELECT id, texto FROM documentos")
rows = cursor.fetchall()
for r in rows:
    emb = encoder.encode(r[1]).astype("float32")
    docs.append({"id": r[0], "texto": r[1], "embedding": emb})
emb_matrix = np.array([d["embedding"] for d in docs])
faiss.normalize_L2(emb_matrix)
faiss_index.add(emb_matrix)
conn.close()

MODEL_NAME = "gpt2"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    device=-1
)

def buscar_contexto(pergunta, top_k=2):
    q_emb = encoder.encode(pergunta).astype("float32")
    faiss.normalize_L2(q_emb.reshape(1, -1))
    D, I = faiss_index.search(q_emb.reshape(1, -1), top_k)
    resultados = []
    for idx in I[0]:
        resultados.append(docs[idx]["texto"])
    return resultados

@app.get("/", response_class=HTMLResponse)
async def homepage():
    with open("static/index.html", "r") as f:
        return f.read()

@app.get("/perguntar")
async def perguntar(q: str):
    contexto_list = buscar_contexto(q)
    contexto_texto = "\n".join(contexto_list)

    prompt = (
        "**You are a helper named WABOT who helped with a project called SafeWater, which built capsules that purify water**. You should answer **only based on the context below**. If you don't know, necessarily answer with the following sentence: 'I currently don't have the answer to your question, but receive weekly updates and I will do my best to satisfy you with my information.'\n"
        f"Context:\n{contexto_texto}\n\n"
        f"Question: {q}\n\n"
        "Resposta:"
    )

    out = generator(prompt, max_new_tokens=100, do_sample=False)  # removido 'temperature'
    resposta = out[0]["generated_text"][len(prompt):].strip()

    return JSONResponse({"pergunta": q, "contexto": contexto_list, "resposta": resposta})






from fastapi import FastAPI
from pydantic import BaseModel 
import os 
from dotenv import load_dotenv 
from google import genai 

app = FastAPI()
class PerguntaEstudante(BaseModel):
    pergunta: str
    nivel: str = "basico"

@app.get("/")
def inicio():
    return {"mensagem": "Português Inteligente está funcionando!"}

@app.post("/perguntar")
def perguntar(dados: PerguntaEstudante):
    return {
       "pergunta_recebida": dados.pergunta,
        "nivel": dados.nivel
    }


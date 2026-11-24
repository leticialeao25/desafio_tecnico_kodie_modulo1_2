from fastapi import FastAPI
from pydantic import BaseModel 
import os 
from dotenv import load_dotenv 
from google import genai 

load_dotenv() #Carrega as variáveis de ambiente do arquivo .env

api_key = os.getenv("GEMINI_API_KEY") #Obtém a chave da API do Gemini do arquivo .env
if not api_key:
    raise ValueError("Chave GEMINI_API_KEY não encontrada no arquivo .env") #Verifica se a chave da API foi carregada corretamente

client = genai.Client(api_key=api_key) #Cria um cliente do Gemini usando a chave da API

app = FastAPI()

class PerguntaEstudante(BaseModel):
    pergunta: str
    nivel: str = "basico"

@app.get("/")
def inicio():
    return {"mensagem": "Português Inteligente está funcionando!"}

@app.post("/perguntar")
def perguntar(dados: PerguntaEstudante):

    prompt = f"""
    Você é um professor de Lingua Portuguesa, didático e paciente. 

    Explique o conteúdo considerando o nível de conhecimento: {dados.nivel}. 
    
    Organize sua explicação com:
    1. Significado e conceito.
    2. Para que serve.
    3. Características.
    4. Como identificar.
    5. Classificações e exemplos.
    6. Aplicação em frases.
    7. Exercícios para praticar.
   Pergunta do estudante: {dados.pergunta}

   Utilize uma linguagem clara e adequada ao nível informado.
    Não invente informações.
    """

    response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt
)

    return {
       "resposta": response.text,
       "nivel": dados.nivel
    }


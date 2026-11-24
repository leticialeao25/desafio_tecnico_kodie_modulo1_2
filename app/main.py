from fastapi import FastAPI, HTTPException
from google.genai import errors
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
import os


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

    try:
        response = client.models.generate_content(
            model="gemini-4-hydrogen",
            contents=prompt
        )
    except errors.ServerError:
        raise HTTPException(
            status_code=503,
            detail="Nosso assistente está temporariamente indisponível. Tente novamente em alguns instantes."
        )

    except errors.ClientError:
        raise HTTPException(
        status_code=502,
        detail="Não foi possível processar sua solicitação junto ao serviço de inteligência artificial."
    )

    return {
       "resposta": response.text,
       "nivel": dados.nivel
    }



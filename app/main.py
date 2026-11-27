from fastapi import FastAPI, HTTPException
from google.genai import errors
from groq import Groq
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
import os
import requests



load_dotenv() #Carrega as variáveis de ambiente do arquivo .env

api_key = os.getenv("GEMINI_API_KEY") #Obtém a chave da API do Gemini do arquivo .env
if not api_key:
    raise ValueError("Chave GEMINI_API_KEY não encontrada no arquivo .env") #Verifica se a chave da API foi carregada corretamente

client = genai.Client(api_key=api_key) #Cria um cliente do Gemini usando a chave da API

GROQ_API_KEY = os.getenv("GROQ_API_KEY") #busca a chave da Groq no arquivo .env.

groq_client = Groq(api_key=GROQ_API_KEY) #cria o cliente que permite a aplicação conversar com a API da Groq.
#é o objeto que usaremos posteriormente para enviar perguntas ao modelo secundário.

app = FastAPI()

class PerguntaEstudante(BaseModel):
    pergunta: str
    nivel: str = "basico"

@app.get("/")
def inicio():
    return {"mensagem": "Português Inteligente está funcionando!"}

def perguntar_groq(pergunta, nivel):
    resposta = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": f"""
                Você é um assistente educacional especializado na língua portuguesa.

                Explique os conteúdos de forma clara, didática e adequada
                ao nível de conhecimento do estudante: {nivel}.

                Quando necessário, utilize exemplos e exercícios para facilitar
                o aprendizado.
                """
            },
            {
                "role": "user",
                "content": pergunta
            }
        ]
    )

    return resposta.choices[0].message.content

@app.post("/perguntar")
def perguntar(dados: PerguntaEstudante):

    prompt = f"""
    Você é um professor de Língua Portuguesa, didático e paciente.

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

        return {
            "resposta": response.text,
            "nivel": dados.nivel,
            "provedor": "Gemini"
        }

    except errors.ServerError:

        print("Gemini indisponível. Tentando Groq...")

        try:
            resposta_groq = perguntar_groq(
                dados.pergunta,
                dados.nivel
            )

            return {
                "resposta": resposta_groq,
                "nivel": dados.nivel,
                "provedor": "Groq"
            }

        except Exception as erro_groq:

            print(f"Erro na Groq: {erro_groq}")

            encaminhar_para_n8n(
                pergunta=dados.pergunta,
                nivel=dados.nivel,
                motivo="Gemini e Groq indisponíveis"
            )

            raise HTTPException(
                status_code=503,
                detail="Nosso assistente está temporariamente indisponível. Tente novamente em alguns instantes."
            )

    except errors.ClientError:

        raise HTTPException(
            status_code=502,
            detail="Não foi possível processar sua solicitação junto ao serviço de inteligência artificial."
        )


def encaminhar_para_n8n(pergunta, nivel, motivo):
    webhook_url = os.getenv("N8N_WEBHOOK_PRODUCAO_URL")

    if not webhook_url:
        print("URL do Webhook n8n não configurada.")
        return

    dados = {
        "pergunta": pergunta,
        "nivel": nivel,
        "motivo": motivo
    }

    try:
        resposta = requests.post(
            webhook_url,
            json=dados,
            timeout=10
        )

        resposta.raise_for_status()

        print("Dúvida encaminhada ao n8n com sucesso!")

    except requests.RequestException as erro:
        print(f"Erro ao encaminhar dúvida ao n8n: {erro}")



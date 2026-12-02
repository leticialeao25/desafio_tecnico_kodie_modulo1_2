from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google.genai import errors
from groq import Groq
from pydantic import BaseModel, Field
from typing import  Literal 
from dotenv import load_dotenv
from google import genai
import os
import requests

class MensagemHistorico(BaseModel):
    papel: Literal["usuario", "ia"]
    conteudo: str


load_dotenv() #Carrega as variáveis de ambiente do arquivo .env

api_key = os.getenv("GEMINI_API_KEY") #Obtém a chave da API do Gemini do arquivo .env
if not api_key:
    raise ValueError("Chave GEMINI_API_KEY não encontrada no arquivo .env") #Verifica se a chave da API foi carregada corretamente

client = genai.Client(api_key=api_key) #Cria um cliente do Gemini usando a chave da API

GROQ_API_KEY = os.getenv("GROQ_API_KEY") #busca a chave da Groq no arquivo .env.

groq_client = Groq(api_key=GROQ_API_KEY) #cria o cliente que permite a aplicação conversar com a API da Groq.
#é o objeto que usaremos posteriormente para enviar perguntas ao modelo secundário.

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5633",
        "http://localhost:5633"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PerguntaEstudante(BaseModel):
   pergunta: str
   nivel: str = "basico"
   historico: list[MensagemHistorico] = Field(default_factory=list)

@app.get("/")
def inicio():
    return {"mensagem": "Português Inteligente está funcionando!"}

def perguntar_groq(pergunta, nivel, historico=None):

    mensagens = [
        {
            "role": "system",
            "content": f"""
           Você é a LêGuia, uma assistente educacional com inteligência artificial,
           especializada em apoiar estudantes em diferentes áreas do conhecimento.

            Seu objetivo é ensinar de forma clara, objetiva, didática e adaptada
            ao nível de conhecimento do estudante: {nivel}.

            REGRAS DE RESPOSTA:

            1. Responda diretamente à pergunta.
            2. Utilize linguagem clara e natural.
            3. Adapte a explicação ao nível do estudante.
            4. Não transforme toda pergunta em uma aula extensa.
            5. Utilize títulos curtos e organizados.
            6. Não utilize títulos inteiramente em letras maiúsculas.
            7. Destaque palavras importantes utilizando Markdown.
            8. Utilize listas quando facilitarem a compreensão.
            9. Evite tabelas.
            10. Utilize exemplos práticos quando forem úteis.
            11. Não repita informações desnecessariamente.
            12. Não invente informações.
            13. Não inclua exercícios automaticamente.
            14. Se o estudante solicitar exercícios, forneça a quantidade exata.
            15. Se solicitar uma explicação simples, seja breve.
            16. Se a pergunta estiver ambígua, peça esclarecimento.

            Evite respostas gigantescas.
            Não inclua todas as seções quando não forem necessárias.
            Não utilize Markdown excessivamente.
            """
        }
    ]

    for mensagem in historico or []:
        mensagens.append({
            "role": "user" if mensagem.papel == "usuario" else "assistant",
            "content": mensagem.conteudo
        })

    mensagens.append({
        "role": "user",
        "content": pergunta
    })

    resposta = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=mensagens
    )

    return resposta.choices[0].message.content

@app.post("/perguntar")
def perguntar(dados: PerguntaEstudante):

    historico_formatado = "\n".join(
        f"{'Estudante' if mensagem.papel == 'usuario' else 'Assistente'}: {mensagem.conteudo}"
        for mensagem in dados.historico
    )

    prompt = f"""
    Você é o Português Inteligente, um assistente educacional especializado
    no ensino da Língua Portuguesa.

    Histórico da conversa:
    {historico_formatado or "Nenhuma mensagem anterior."}

    Considere o histórico para interpretar perguntas incompletas,
    referências e expressões como "ele", "ela", "isso" e "aquilo".

    Seu objetivo é ensinar de forma clara, objetiva e didática.

     Pergunta atual do estudante:
    {dados.pergunta}

    Responda considerando o contexto da conversa e o nível
    de conhecimento selecionado: {dados.nivel}.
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

    except errors.APIError:

        print("Gemini indisponível. Tentando Groq...")

        try:
            resposta_groq = perguntar_groq(
                dados.pergunta,
                dados.nivel,
                dados.historico, 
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



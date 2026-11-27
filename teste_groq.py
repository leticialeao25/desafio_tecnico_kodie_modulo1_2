from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv(override=True)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("Testando o Qwen na Groq...\n")

try:
    resposta = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": "Explique a diferença entre sujeito e predicado de forma simples, com um exemplo."
            }
        ]
    )

    print(resposta.choices[0].message.content)

except Exception as erro:
    print("\nErro:", erro)
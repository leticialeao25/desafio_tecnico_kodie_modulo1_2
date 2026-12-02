# 📚 LêGuia
### Conhecimento que acolhe. Aprendizado que transforma.

A **LêGuia** é uma assistente educacional desenvolvida com Inteligência Artificial para apoiar estudantes em diferentes áreas do conhecimento.

Seu propósito é tornar o aprendizado mais acessível, acolhedor e individualizado, ajudando estudantes a esclarecer dúvidas, compreender conteúdos e desenvolver novos conhecimentos, respeitando seu próprio ritmo.

> Aprender não precisa ser solitário.

## 💡 Sobre o projeto

Estudar nem sempre é fácil. Às vezes, faltam respostas, paciência, orientação ou alguém que explique de outra maneira.

A LêGuia nasceu da percepção de que muitas pessoas enfrentam dificuldades durante sua jornada de aprendizagem: não sabem por onde começar, onde pesquisar, quais fontes consultar ou como compreender determinados conteúdos.

A ideia também foi influenciada por uma experiência pessoal: em 2026, tive a oportunidade de alfabetizar uma criança de 7 anos. Essa vivência ampliou minha percepção sobre a importância de ensinar com paciência, respeitando o tempo e as necessidades de cada estudante.

A LêGuia nasceu de uma experiência pessoal, mas foi pensada para acolher muitas jornadas de aprendizado.

## 🎯 Problema identificado

Estudantes podem encontrar dificuldades para:

- Compreender conteúdos e conceitos.
- Encontrar explicações adequadas ao seu nível de conhecimento.
- Identificar caminhos e fontes confiáveis para estudar.
- Organizar sua jornada de aprendizagem.
- Ter apoio durante momentos de dificuldade.

## 🚀 Solução proposta

A LêGuia utiliza Inteligência Artificial para oferecer uma experiência de aprendizagem interativa.

A aplicação permite que o estudante envie perguntas e receba respostas adaptadas ao nível de conhecimento informado.

A solução integra modelos de IA e um fluxo de automação para processar solicitações e encaminhar situações previstas no sistema.

## 🤖 Inteligência Artificial e prompt engineering

A aplicação utiliza instruções estruturadas para orientar o comportamento da LêGuia.

O prompt define:

- Identidade e objetivo da assistente.
- Linguagem clara e acessível.
- Adaptação ao nível de conhecimento.
- Regras para organizar as respostas.
- Comportamento acolhedor e didático.
- Orientações para evitar informações inventadas.

O histórico da conversa também é utilizado para manter o contexto entre as mensagens.

## 🛠️ Tecnologias utilizadas

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Google Gemini
- Groq
- n8n
- Git e GitHub

## ⚙️ Funcionamento da aplicação

1. O estudante acessa a interface da LêGuia.
2. Envia uma pergunta e informa seu nível de conhecimento.
3. O frontend encaminha os dados para a API desenvolvida com FastAPI.
4. O backend organiza a solicitação e o histórico da conversa.
5. A aplicação utiliza os modelos de IA integrados para gerar uma resposta.
6. Quando necessário, o fluxo de automação com n8n participa do encaminhamento da solicitação.
7. A resposta é apresentada ao estudante na interface.

## 🧩 Desafios técnicos e soluções

Durante o desenvolvimento, enfrentamos desafios relacionados à configuração do ambiente, integração entre frontend e backend e comunicação com os serviços de Inteligência Artificial.

### 1. Erro de importação do módulo FastAPI

**Problema:** ocorrência do erro `ModuleNotFoundError: No module named 'app'`.

**Causa:** o comando de inicialização estava sendo executado fora do diretório principal do projeto.

**Solução:** acessamos a pasta correta e executamos o servidor a partir dela:

```bash
python -m uvicorn app.main:app --reload
```

### 2. Dependência Groq não encontrada

**Problema:** ocorrência do erro `ModuleNotFoundError: No module named 'groq'`.

**Causa:** a biblioteca necessária não estava instalada no ambiente Python utilizado.

**Solução:**

```bash
pip install groq
```

### 3. Problemas de comunicação entre frontend e backend

**Problema:** erros nas requisições entre a interface e a API, incluindo respostas HTTP 400 em requisições OPTIONS.

**Causa:** a configuração de CORS não contemplava todas as origens utilizadas durante os testes locais.

**Solução:** ajustamos a configuração de CORS no FastAPI para incluir as origens utilizadas pelo servidor frontend.

### 4. Indisponibilidade do modelo de IA

**Problema:** o modelo Gemini apresentou indisponibilidade durante alguns testes.

**Solução:** utilizamos a API da Groq como alternativa, permitindo que a aplicação continuasse processando perguntas.

### 5. Integração com o n8n

**Desafio:** integrar o backend desenvolvido com FastAPI ao fluxo de automação do n8n.

**Solução:** ajustamos a comunicação entre a API e o fluxo de automação e realizamos testes para validar o encaminhamento das solicitações.

### 6. Diferenças de configuração entre máquinas

**Problema identificado:** uma aplicação pode funcionar corretamente em um computador e apresentar erros quando executada em outra máquina.

**Possíveis causas:**

- Diferentes versões do Python.
- Bibliotecas e dependências instaladas.
- Configurações do ambiente virtual.
- Variáveis de ambiente e chaves de API.
- Portas e endereços utilizados pelos serviços.
- Configurações de rede.

**Solução e cuidados:** identificamos a importância de padronizar o ambiente de desenvolvimento, instalar as dependências necessárias e configurar corretamente as variáveis de ambiente em cada máquina.

**Aprendizado:** o funcionamento de uma aplicação depende não apenas do código-fonte, mas também da configuração do ambiente em que ela será executada.

## 📂 Estrutura do projeto

```text
LêGuia/
├── app/
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── img/
├── .gitignore
└── README.md
```


### 🔄 Mudança de identidade do projeto

Durante o desenvolvimento, o projeto passou por uma mudança de identidade visual e de nome, deixando de se chamar **Português Inteligente** e passando a se chamar **LêGuia**.

Por esse motivo, algumas capturas de tela, registros históricos e evidências ainda apresentam o nome anterior. Os arquivos e identificações atuais foram atualizados conforme a nova identidade do projeto.

É importante destacar que **Português Inteligente e LêGuia são o mesmo projeto**. A mudança representa a evolução da proposta inicial para uma assistente educacional mais abrangente, voltada ao apoio da aprendizagem em diferentes áreas do conhecimento.

## ▶️ Como executar o projeto

### Pré-requisitos

- Python instalado.
- Git instalado.
- Credenciais de acesso aos serviços de IA utilizados.

### Instalação

Clone o repositório:

```bash
git clone https://github.com/leticialeao25/desafio_tecnico_kodie_modulo1_2.git
```

Acesse a pasta:

```bash
cd desafio_tecnico_kodie_modulo1_2
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```bash
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure as variáveis de ambiente necessárias para as integrações de IA.

Inicie o backend:

```bash
python -m uvicorn app.main:app --reload
```

A interface frontend deve ser aberta por um servidor local, conforme a configuração do projeto.

## 🔐 Segurança

As chaves de API e credenciais devem ser armazenadas em variáveis de ambiente.

Arquivos com informações sensíveis não devem ser publicados no GitHub.

## 🎓 Sobre o desafio

Projeto desenvolvido como parte do **Desafio Técnico KODIE — IA e Automação**, com o objetivo de transformar um problema do cotidiano em uma solução funcional utilizando Inteligência Artificial, APIs e automação.

## 👩‍💻 Desenvolvedora

Projeto idealizado e desenvolvido por **Leticia Leão**.

GitHub: https://github.com/leticialeao25
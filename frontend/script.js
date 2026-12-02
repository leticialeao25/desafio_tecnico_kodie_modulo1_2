const formulario = document.getElementById("formPergunta");
const campoPergunta = document.getElementById("perguntas");
const campoNivel = document.getElementById("nivel");
const botaoEnviar = document.getElementById("btnEnviar");
const historico = document.getElementById("historico");
let mensagensHistorico = [];


formulario.addEventListener("submit", async function(event) {

    event.preventDefault();

    const pergunta = campoPergunta.value.trim();
    const nivel = campoNivel.value;
    const perguntaUsuario = pergunta;

    if (!pergunta) {
    alert("Por favor, digite uma pergunta!");//Mostra um aviso na tela
    campoPergunta.focus(); //Coloca o cursor de volta no campo onde o usuário escreve
    return; //Interrompe a execução do código
}

const cardConversa = adicionarPergunta(pergunta);

    //Estado de carregamento
    botaoEnviar.disabled = true;
    botaoEnviar.innerHTML = "⏳ Enviando...";


     //tenta executar o código
    try {
       const resposta = await fetch("http://127.0.0.1:8000/perguntar", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                pergunta: pergunta,
                nivel: nivel,
                historico: mensagensHistorico
            })

        });

        if (!resposta.ok) {
        throw new Error("Erro ao obter resposta do servidor");
}

        const dados = await resposta.json();
        console.log(dados);
        mensagensHistorico.push({
        papel: "usuario",
        conteudo: pergunta
});

    mensagensHistorico.push({
    papel: "ia",
    conteudo: dados.resposta
});

        cardConversa.querySelector(".card-resposta").innerHTML = `
        <h3>💡 Resposta</h3>
        ${marked.parse(dados.resposta)}
 `; 



    } //trata o erro.
     catch (erro) {

       console.error("Erro ao conectar com o servidor:", erro);

        cardConversa.querySelector(".card-resposta").innerHTML = `
            <h3>💡 Resposta</h3>
            <p class="p-respostaIA">
                ❌ Ops! Não foi possível obter uma resposta.
                Verifique sua conexão e tente novamente.
            </p>
        `;

    } finally {
     // Reativa o botão
    botaoEnviar.disabled = false;
    botaoEnviar.innerHTML = '<img src="./img/enviar.svg" alt="" class="img"> Enviar pergunta';
   }

   }); // Fecha o evento submit

// Expande o textarea conforme o usuário digita
campoPergunta.addEventListener("input", function () {

    campoPergunta.style.height = "auto";

    campoPergunta.style.height = campoPergunta.scrollHeight + "px";

});

// Enter envia a pergunta
// Shift + Enter quebra a linha
// event.key === "Enter" → a tecla pressionada foi Enter.
//!event.shiftKey → Shift não está pressionado.
campoPergunta.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault(); 
        formulario.requestSubmit();

    }

});

function adicionarPergunta(pergunta) {

    const cardConversa = document.createElement("div");

    cardConversa.classList.add("card-conversa");

    cardConversa.innerHTML = `
        <div class="card-pergunta">
            <h3>👤 Sua pergunta</h3>
            <p>${pergunta}</p>
        </div>

        <div class="card-resposta">
            <h3>💡 Resposta</h3>
            <p>🤖 A inteligência artificial está pensando...</p>
        </div>
    `;

    historico.prepend(cardConversa);

    return cardConversa;
}
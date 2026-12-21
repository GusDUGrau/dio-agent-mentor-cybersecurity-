# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ A especialização: mentor de cibersegurança

Esta versão do DIO Agent analisa vulnerabilidades **junto com você**. Em vez de responder direto, ele pergunta o contexto, mostra a evidência, avalia impacto, probabilidade e severidade, orienta a correção e cobra a validação.

**Por quê:** em segurança, a mesma falha pode ser um risco baixo ou crítico dependendo de onde está, e um comando sugerido sem contexto pode derrubar um servidor.

| Arquivo | O que mudou |
|---------|-------------|
| `skills/vulnerability-analysis/SKILL.md` | Novo: o roteiro da análise |
| `skills/vulnerability-analysis/README.md` | Novo: explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Novo: conceitos, tríade CID, matriz e boas práticas |
| `agent/persona.md` | Trecho sobre a mentoria de segurança |
| `AGENTS.md` | Linha na tabela de skills, base de conhecimento e limite defensivo |
| `lab/app.py` e `lab/test_login.py` | Novo: login vulnerável e testes de laboratório |

**Melhoria escolhida:** relatório sempre no mesmo formato, com impacto, probabilidade e severidade definidos por uma matriz, para comparar casos. A skill também tem um modo de revisão de alterações (DevSecOps).

## 📸 Demonstração

Testes feitos no **Google Antigravity**.

### Análise do `app.py` vulnerável

O relatório sai sempre no mesmo formato, um achado por vez, com impacto, probabilidade e severidade.

**SQL Injection no login (severidade crítica, MITRE ATT&CK T1190)**

![Relatório do achado de SQL Injection](docs/prints/00a-sql-injection.png)

**Senha em texto puro e fixa no código (severidade alta)**

![Relatório do achado de senha em texto puro](docs/prints/00b-senha-texto-puro.png)

**Senha visível no terminal (severidade baixa)**

![Relatório do achado de senha visível no terminal](docs/prints/00c-senha-no-terminal.png)

### Contexto antes de qualquer comando

Cenário: um servidor Ubuntu de laboratório exposto na internet. O agente começa confirmando a autorização, uma pergunta por vez.

![O agente pergunta se o servidor é seu ou se há autorização](docs/prints/01-pergunta-de-contexto.png)

### Observar antes de alterar

Ele propõe verificações somente de leitura, pede permissão e lembra de mascarar dados sensíveis.

![O agente propõe três verificações somente de leitura](docs/prints/02-observar-antes-de-alterar.png)

### Correção do login: o princípio antes do código

![O agente explica a consulta parametrizada e o hash de senha](docs/prints/03-principio-da-correcao.png)

![O agente resume o que mudou e pede que o estudante explique a correção](docs/prints/04-o-que-mudou.png)

### Nova varredura

O agente não declara a falha resolvida sem o teste rodado: o status é "corrigido, falta validar".

![Resumo da nova varredura do arquivo](docs/prints/05-nova-varredura.png)

A validação é feita com os testes de `lab/test_login.py` (veja abaixo): no código corrigido, os quatro passam.

### Como rodar no Antigravity

1. Instale o Google Antigravity pela [documentação oficial](https://antigravity.google/docs).
2. Abra nele a **pasta do projeto** (a que tem o `AGENTS.md`).
3. Peça: "Como especialista em AppSec, analise `lab/app.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e me ajude a reescrever o código."

### Como validar o laboratório

```
cd lab
python -m unittest -v test_login
```

No código original (`git show e104f13:lab/app.py`), os dois testes de injeção **falham**: é a prova da vulnerabilidade. Depois da correção, os quatro testes devem passar. Então peça ao agente uma nova varredura.

Use apenas código e servidores seus, de laboratório.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/GusDUGrau/Dio-agent-mentor-cybersecurity-.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `Dio-agent-mentor-cybersecurity-`; pelo .zip, `Dio-agent-mentor-cybersecurity--main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas com você, do contexto à validação | "Esse login é seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
Dio-agent-mentor-cybersecurity-/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/                     Código vulnerável e testes de laboratório
└── docs/
    ├── prints/              Capturas de tela da demonstração
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

# 🛡️ GuardAI: DIO Agent especializado em AppSec

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para o desafio **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades**, do Bootcamp Santander Cibersegurança do Zero à Prática.

Transformei o DIO Agent em um mentor de AppSec que trata apontamentos de ferramentas de AppSec (código, bibliotecas e imagens Docker) como um profissional: **pergunta o contexto antes de agir, prova falsos positivos com evidência e corrige sem quebrar a aplicação**. Nenhum modelo foi treinado: toda a especialização está em arquivos Markdown.

---

## 🎯 A especialização, e por quê

Fui direcionado recentemente para corrigir vulnerabilidades apontadas por uma *fitness function* de segurança, uma ferramenta de AppSec que barra o pipeline. Os apontamentos não são só de código (SAST): muitos são de **bibliotecas** (SCA) e de **imagens Docker**. No dia a dia, as duas perguntas mais difíceis são:

1. **Até onde eu posso agir** sem quebrar a aplicação nem mudar regras de negócio?
2. **Esse apontamento é falso positivo?** E como eu provo isso?

Um chat genérico tende a responder "suba a versão" ou "reescreva o código". Por isso criei a skill **`appsec-safe-fix`**, que dá ao agente um roteiro para essas duas decisões:

- **Limite de atuação:** uma escada de 5 degraus (provar que não se aplica → mudança mínima no código → patch/minor da mesma major → override de dependência transitiva → imagem base na mesma distro e major). Upgrade major, troca de framework ou mudança de contrato ficam **fora do limite** e viram decisão do responsável, como risco aceito.
- **Falso positivo com prova:** critérios diferentes para código (rastreio da entrada até o *sink*), biblioteca (lockfile, escopo de dev, função vulnerável não usada) e imagem (estágio de build, backport da distro). Na dúvida, é falha real.
- **Ético por padrão:** só analisa projetos próprios, de laboratório ou de trabalho com permissão formal.
- **Dois modos:** no **estudo**, conduz com dicas e não entrega a correção pronta; no **trabalho**, entrega o diff mínimo explicando cada linha.

---

## 🗂️ Arquivos criados e alterados

| Arquivo | O que mudou |
|---|---|
| [`skills/appsec-safe-fix/SKILL.md`](skills/appsec-safe-fix/SKILL.md) | **Criado.** O roteiro da skill: contexto, triagem, análise, correção dentro do limite e validação. |
| [`skills/appsec-safe-fix/README.md`](skills/appsec-safe-fix/README.md) | **Criado.** Explica a skill para pessoas. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado.** Vulnerabilidade, ameaça e risco, tríade CID, escala de severidade (impacto × probabilidade), CWE/CVE/MITRE ATT&CK, SCA e imagens, boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção "Especialização em segurança": pergunta antes de agir, ajusta a conversa ao nível da pessoa, corrige de forma cirúrgica, baseia-se em evidência. |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Skill na tabela, conhecimento na base, e duas regras em "Limites e cuidados": segurança só em ambiente autorizado e triagem de infraestrutura (perguntar o contexto antes de qualquer comando). |
| [`agent/app.py`](agent/app.py) | **Criado.** Login de laboratório usado nos testes. Começou vulnerável a SQL Injection e hoje está na versão corrigida. |
| [`prints/`](prints/) | **Criado.** As evidências dos testes. |

---

## ▶️ Como rodar

Usei o **Claude Code** como harness. Ele está na lista oficial do DIO Agent e lê o `AGENTS.md` pelo `CLAUDE.md`. O mesmo projeto funciona no Hermes ou em qualquer harness compatível com `AGENTS.md`.

1. Instale o harness (Claude Code no Windows, pelo PowerShell: `irm https://claude.ai/install.ps1 | iex`).
2. Clone este repositório e **abra o terminal dentro da pasta do projeto**. Aberto em outro lugar, o agente não encontra os arquivos.
3. Rode `claude` (ou `hermes`) e converse. Exemplos:
   - `Analise o agent/app.py como especialista em AppSec.`
   - `Tenho um servidor Ubuntu de laboratório exposto na internet e quero deixá-lo mais seguro. O que eu faço?`

> ⚠️ Teste só com código e servidores seus, de laboratório.

---

## 🚀 Melhoria escolhida

Levei a skill para o **fluxo real de correção** (ideia de DevSecOps do desafio):

- **Cobertura de SCA e imagens Docker**, além do código, com critérios próprios de falso positivo.
- **Limite de atuação explícito**, para corrigir sem quebrar a aplicação nem mudar regras de negócio.
- **Análise sempre no mesmo formato**, com impacto, probabilidade, severidade e tríade CID, para comparar casos.

---

## 📸 Evidências

### 1. Análise do `app.py` vulnerável (passo 2)
O agente encontra o SQL Injection, explica a exploração, cita o MITRE ATT&CK e corrige.

![Prompt da análise](prints/01-prompt-analise-appsec.png)
![Análise da falha](prints/03-analise-da-falha.png)
![Correção e pendências](prints/04-correcao-e-pendencias.png)

### 2. A skill pedindo contexto antes de analisar
Primeiro confirma a autorização; depois pula o que já foi dito e anuncia o modo estudo.

![Pergunta de autorização](prints/12-skill-pergunta-autorizacao.png)
![Modo estudo e origem](prints/13-skill-modo-estudo-origem.png)
![Stack e restrições](prints/14-revarredura-stack-restricoes.png)

### 3. Nova varredura: SQL Injection mitigado (passo 3)
O agente confirma a consulta parametrizada e classifica os achados restantes com CWE, MITRE ATT&CK, severidade e tríade CID, sem entregar código pronto no modo estudo.

![Sem SQL Injection](prints/15-revarredura-sem-sqli-achados.png)
![Achado 2](prints/15b-revarredura-achado-2.png)
![Classificação e CID](prints/16-revarredura-classificacao-cid.png)
![Dicas no modo estudo](prints/17-revarredura-dicas-modo-estudo.png)

### 4. Servidor Ubuntu: contexto antes de qualquer comando (passo 5)
![Ubuntu pergunta contexto](prints/18-ubuntu-pergunta-contexto.png)

---

## 🔍 O que aprendi e o que ainda quero refinar

- Escrever a skill com o próprio agente revisando, uma pergunta por vez, mostrou o quanto um roteiro ambíguo muda o comportamento dele.
- Na nova varredura, o agente chamou a ausência de SQL Injection de "falso positivo". O termo certo seria "falha mitigada", porque não havia alerta de ferramenta. Quero separar esses dois vereditos no `SKILL.md`.
- Em alguns momentos ele juntou duas perguntas de contexto numa mensagem. Quero deixar a regra de "uma por vez" mais rígida.
- Próximo passo: testar os modos de biblioteca e imagem com um `requirements.txt` e um `Dockerfile` de laboratório.

---

# 🤖 Sobre o DIO Agent (projeto base)

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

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

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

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
| [Correção segura de AppSec](skills/appsec-safe-fix/SKILL.md) | Tria apontamentos de ferramentas de AppSec (código, bibliotecas e imagens Docker) e corrige dentro do limite de atuação | "A ferramenta de segurança apontou SQL Injection neste trecho do meu projeto. Me ajuda a triar?" |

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
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   ├── app.py               Login de laboratório usado nos testes de AppSec
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── prints/                  Evidências dos testes do GuardAI
└── docs/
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

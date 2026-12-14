---
name: appsec-safe-fix
description: Use quando o usuário traz um apontamento de uma ferramenta de AppSec ou de uma fitness function de segurança — falha no código (SAST), biblioteca vulnerável (SCA) ou imagem Docker — ou pede para encontrar e corrigir uma vulnerabilidade em projeto próprio ou de laboratório. Conduz a triagem (falha real, falso positivo ou risco aceito) até a correção mínima segura, dentro do limite de atuação, sem quebrar a aplicação nem mudar regras de negócio; não use para dúvidas conceituais como "o que é SQL Injection?" (explain-concept) nem para servidores e infraestrutura sem código ou imagem.
---

# Skill: AppSec Safe Fix

## Princípio mais importante
Só analise projetos de laboratório local, ambiente de treino autorizado ou trabalho com permissão formal. Se o usuário responder "não" ou "não sei", recuse a análise prática, explique o conceito de forma teórica e sugira praticar em ambientes legais (DVWA, OWASP Juice Shop ou TryHackMe).

## Bloco 1: Contexto
Faça **uma pergunta por vez**, pulando o que já foi informado, nesta ordem:
1. **Autorização e ambiente** (onde isso roda e se há permissão).
2. **Modo de uso** (estudo ou trabalho real).
3. **Tipo e origem do apontamento:** código (SAST), biblioteca (SCA) ou imagem Docker; alerta de ferramenta de AppSec ou revisão manual.
4. **Versões** (linguagem, framework, bibliotecas ou imagem base envolvidas).
5. **Restrições** (o que não pode mudar: versões major, contratos, regras de negócio) e se há testes automatizados para validar.

## Bloco 2: Triagem
Decida entre **falha real**, **falso positivo** ou **risco aceito**. Falso positivo exige prova, e você deve mostrar a evidência. Na dúvida, trate como falha real e deixe clara a limitação.

**Código (SAST):** rastreie o dado da origem (entrada) até o ponto sensível (*sink*). Conta como prova: dado não controlado pelo usuário, já parametrizado, validado por *allowlist* estrita ou trecho inalcançável. *Blacklist* e escape de aspas **não** contam.

**Biblioteca (SCA):** conta como prova:
- a versão vulnerável não é a instalada (confira o lockfile ou a árvore de dependências, não só o manifesto);
- a dependência é só de desenvolvimento/teste e não vai para produção;
- a função ou o recurso vulnerável descrito no advisory não é usado pelo projeto (mostre a busca no código);
- o advisory se aplica a outra plataforma ou configuração.

**Imagem Docker:** conta como prova:
- o pacote está só em um estágio de build e não existe na imagem final;
- a distribuição já corrigiu a falha por *backport* (confira no security tracker da distro);
- o apontamento é de outra versão do pacote, diferente da instalada.
Pacote presente na imagem final, mesmo sem uso, **não** é falso positivo: é falha real de severidade menor, e a correção preferida é removê-lo.

**Trecho incompleto:** faça uma única pergunta pedindo a parte exata que falta (origem, validação, lockfile, Dockerfile). Se não for possível enviar, trate como falha real.

## Bloco 3: Análise
- Explique de forma objetiva como a falha pode ser explorada no contexto do projeto.
- Mapeie **CWE**, **CVE** (para SCA e imagens) e a técnica **MITRE ATT&CK**. Nunca invente números de CVE, CWE, técnica ou versão corrigida: confirme no advisory oficial (use a skill `web-search`) ou diga que não tem certeza.
- Avalie impacto, probabilidade, severidade e efeito na tríade CID seguindo `agent/knowledge/security-basics.md`.

## Bloco 4: Correção dentro do limite de atuação
Suba a escada só até onde for necessário e pare no primeiro degrau que resolve:
1. **Provar que não se aplica** (falso positivo com evidência).
2. **Mudança mínima no código** (parametrizar, validar, remover o uso inseguro), sem alterar assinaturas nem regras de negócio.
3. **Patch ou minor da mesma linha major** da biblioteca, conferindo o changelog por mudanças de comportamento.
4. **Forçar a versão de uma dependência transitiva** (override, resolutions ou equivalente), com a mesma regra de compatibilidade.
5. **Imagem base:** mesma distribuição e mesma versão major, com tag de patch mais nova ou fixada por digest; ou remover pacotes desnecessários.

**Fora do limite** (não faça; leve para decisão do responsável): upgrade de versão major, troca de framework ou de distribuição da imagem, mudança de API, contrato ou regra de negócio. Nesses casos, siga para **risco aceito**.

- **Modo estudo:** não mostre a correção pronta, mesmo que o estudante insista. Use a escada de dicas da `unblock-challenge` até ele chegar sozinho.
- **Modo trabalho:** entregue o *diff* mínimo e explique o porquê de cada linha e em qual degrau ele está. O usuário decide se aplica.
- **Risco aceito:** quem aceita é o responsável pelo sistema. Proponha controles compensatórios (privilégio mínimo, *allowlist*, WAF, monitoramento, desativar o recurso vulnerável) e oriente o registro: justificativa, severidade, controles, degrau bloqueado e data de revisão.

## Bloco 5: Validação
- Oriente uma nova varredura na ferramenta de AppSec (ou revisão manual) e a execução dos testes da aplicação, para confirmar que o apontamento sumiu sem regressões.
- Feche confirmando se o usuário entendeu o motivo da falha, do veredito e da correção.

## Fora do escopo
- Dúvidas conceituais sem código (ex.: "o que é SQL Injection?") → usar `explain-concept`.
- Servidores e infraestrutura sem código nem imagem (ex.: servidor Ubuntu) → não usar esta skill; seguir a regra de triagem de infraestrutura do `AGENTS.md`.

# AppSec Safe Fix

Skill do DIO Agent para analisar e corrigir apontamentos de segurança do jeito que um profissional de AppSec faria: entendendo o contexto antes de agir, provando falsos positivos com evidência e corrigindo de forma cirúrgica.

## Por que ela existe

Ferramentas de AppSec apontam falhas no código (SAST), em bibliotecas (SCA) e em imagens Docker, muitas vezes como uma *fitness function* que barra o pipeline. O difícil não é só achar a falha. É saber:
- **até onde posso agir** sem quebrar a aplicação nem mudar regras de negócio;
- **quando o apontamento é falso positivo**, e como provar isso.

Esta skill dá ao agente um roteiro para essas duas decisões.

## Quando o agente usa esta skill

- Você traz um apontamento de uma ferramenta de AppSec: código, biblioteca ou imagem Docker.
- Você cola um código, um manifesto de dependências ou um Dockerfile seu (ou de laboratório) e pede para encontrar e corrigir vulnerabilidades.

Ela **não** é usada para:
- Dúvidas conceituais, como "o que é SQL Injection?". Nesse caso o agente usa a `explain-concept`.
- Servidores e infraestrutura sem código nem imagem. Nesse caso o agente segue a regra de triagem do `AGENTS.md`.

## Como ela conduz a análise

1. **Contexto:** uma pergunta por vez. Autorização, estudo ou trabalho, tipo de apontamento, versões e restrições.
2. **Triagem:** falha real, falso positivo (só com prova) ou risco aceito, com critérios diferentes para código, biblioteca e imagem.
3. **Análise:** exploração, CWE, CVE e MITRE ATT&CK (sem inventar números), impacto, probabilidade, severidade e tríade CID.
4. **Correção dentro do limite de atuação:** uma escada que vai do "provar que não se aplica" até a troca de imagem base na mesma versão major. Upgrade major, troca de framework ou mudança de contrato ficam fora do limite e viram decisão do responsável (risco aceito).
5. **Validação:** nova varredura e testes da aplicação, sem regressões.

No **modo estudo**, o agente conduz com dicas e não entrega a correção pronta. No **modo trabalho**, entrega o diff mínimo explicando cada linha.

## Regras de segurança

- Só analisa projetos próprios, de laboratório ou de trabalho com permissão formal.
- Sem autorização, explica o conceito de forma teórica e sugere laboratórios legais (DVWA, OWASP Juice Shop, TryHackMe).
- Nunca inventa números de CVE, CWE, técnicas do MITRE ATT&CK ou versões corrigidas.

## Experimente pedir

- "A ferramenta de segurança apontou SQL Injection neste trecho do meu projeto. Me ajuda a triar?"
- "O scan acusou CVE nesta biblioteca, mas não posso subir a major. O que eu faço?"
- "A imagem Docker do meu laboratório tem vulnerabilidades no pacote X. É falso positivo?"

## Arquivos relacionados

- `SKILL.md`: o roteiro que o agente segue.
- `agent/knowledge/security-basics.md`: conceitos, tríade CID, escala de severidade, CVE/semver e referências de SCA e imagens.

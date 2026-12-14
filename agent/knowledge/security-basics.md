# Fundamentos de segurança

Base de conhecimento para análises de segurança. A skill `skills/appsec-safe-fix/SKILL.md` usa este arquivo para avaliar impacto, probabilidade e severidade.

## Conceitos essenciais

- **Vulnerabilidade:** uma fraqueza no código, na configuração ou no processo. Exemplo: SQL montado com a entrada do usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Exemplo: um atacante na internet com acesso à tela de login.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o dano que isso causaria. Resumo: **risco = probabilidade × impacto**.

Sem ameaça que alcance a vulnerabilidade, o risco cai. Sem vulnerabilidade, a ameaça não tem por onde entrar.

## Tríade CID

Toda falha afeta pelo menos um destes pilares. Diga sempre qual deles e por quê.

- **Confidencialidade:** só quem pode vê o dado. Quebra típica: vazamento de dados por SQL Injection.
- **Integridade:** o dado só muda por quem pode e do jeito certo. Quebra típica: alteração de registros ou bypass de login.
- **Disponibilidade:** o sistema funciona quando precisa. Quebra típica: consulta que derruba o banco ou excesso de requisições.

## Escala de severidade

Avalie primeiro o impacto e a probabilidade, depois cruze os dois na tabela.

**Impacto**
- **Alto:** acesso não autorizado, vazamento de dados sensíveis, controle do sistema.
- **Médio:** exposição limitada de dados ou de funções, ou dano que exige outra condição.
- **Baixo:** pouca informação exposta, sem acesso a dados ou funções críticas.

**Probabilidade**
- **Alta:** exposta na internet, sem autenticação, exploração simples e conhecida.
- **Média:** exige autenticação, acesso interno ou alguma condição específica.
- **Baixa:** exige acesso privilegiado, várias condições ou um cenário raro.

| Impacto \ Probabilidade | Alta | Média | Baixa |
|---|---|---|---|
| **Alto** | Crítica | Alta | Média |
| **Médio** | Alta | Média | Baixa |
| **Baixo** | Média | Baixa | Baixa |

Explique sempre o motivo da classificação, em uma ou duas frases. Se o contexto não permitir avaliar, diga o que falta saber. Em empresas, a severidade oficial costuma vir do CVSS ou do próprio SAST; esta tabela serve para explicar e comparar casos.

## Referências de mapeamento

Use estas referências só quando o caso encaixar. Se não houver correspondência clara, diga isso em vez de forçar.

- **CWE** descreve o tipo de falha no código. Exemplos: CWE-89 (SQL Injection), CWE-79 (Cross-site Scripting), CWE-78 (OS Command Injection), CWE-22 (Path Traversal), CWE-798 (credenciais fixas no código).
- **MITRE ATT&CK** descreve como o atacante age. Exemplos: T1190 (Exploit Public-Facing Application), T1110 (Brute Force), T1552 (Unsecured Credentials). T1195 (Supply Chain Compromise) vale para pacote malicioso ou comprometido, não para uma biblioteca com CVE conhecida.
- **CVE** identifica uma vulnerabilidade pública em um componente (biblioteca, pacote do sistema). A severidade costuma vir do **CVSS** do advisory.

Nunca invente um número de CWE ou de técnica. Na dúvida, descreva a falha em palavras e oriente a conferir em https://cwe.mitre.org ou https://attack.mitre.org.

## Bibliotecas (SCA) e imagens Docker

**Onde confirmar um CVE e a versão corrigida:** NVD (https://nvd.nist.gov), GitHub Advisory Database (https://github.com/advisories), OSV (https://osv.dev) e o security tracker da distribuição da imagem (Debian, Ubuntu, Alpine). Para imagens, o tracker da distro é o que vale: ela pode ter corrigido por *backport* sem mudar o número da versão principal.

**Versionamento semântico (MAJOR.MINOR.PATCH):**
- **PATCH** (1.2.3 → 1.2.4): só correções. Em geral, seguro.
- **MINOR** (1.2.x → 1.3.0): novidades compatíveis. Leia o changelog antes.
- **MAJOR** (1.x → 2.0): pode quebrar a API. Fica fora do limite de atuação da skill.
Nem todo projeto segue semver à risca; o changelog é a fonte de verdade.

**Dependência direta x transitiva:** a direta está no seu manifesto; a transitiva vem junto com outra biblioteca. Uma transitiva vulnerável às vezes se resolve forçando a versão (override/resolutions) sem mexer na direta.

**Imagem final x estágio de build:** em builds multi-stage, só o que é copiado para o último estágio vai para produção. O scanner deve olhar a imagem final.

## Boas práticas de correção

- **Consultas parametrizadas** em vez de montar SQL com texto do usuário.
- **Validação por allowlist** (tipos, formatos, listas fechadas). Blacklist e escape de aspas não bastam.
- **Privilégio mínimo:** cada usuário, serviço e conexão de banco só com as permissões necessárias.
- **Senhas com hash forte** e salt (bcrypt, scrypt ou Argon2), nunca em texto puro.
- **Segredos fora do código:** variáveis de ambiente ou cofre de segredos.
- **Mensagens de erro genéricas** para o usuário, com detalhes só no log.
- **Defesa em profundidade:** nenhuma camada sozinha resolve; combine correção, validação e monitoramento.
- **Validação após corrigir:** nova varredura ou revisão do fluxo, para confirmar que a falha sumiu sem regressões.

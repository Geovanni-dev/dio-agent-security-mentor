# 🛡️ DIO Agent — especialização em AppSec / Cibersegurança

> Fork do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) especializado para o desafio **"Especializando o DIO Agent"** da [DIO](https://dio.me): o mentor de estudos ganha uma skill de **análise de vulnerabilidades (AppSec)**, exercitada num laboratório local de SQL Injection.

---

## 🎯 A especialização

O DIO Agent original ajuda com plano de estudos, desbloqueio de desafios, explicação de conceitos e revisão de portfólio. Este fork adiciona uma frente de **cibersegurança**: quando o estudante compartilha código, configuração ou um cenário de infraestrutura e pergunta sobre riscos de segurança, o agente passa a agir como um **especialista em AppSec**.

**Por quê essa especialização:** segurança é uma área onde uma sugestão genérica pode causar dano real — o mesmo comando que protege um ambiente de laboratório pode derrubar outro em produção. Por isso a skill não entrega comandos nem correções de cabeça: ela ensina o estudante a **pensar em risco antes de agir** — entender o contexto, identificar a vulnerabilidade pelo nome técnico (OWASP / MITRE ATT&CK), avaliar impacto/probabilidade/severidade e só então orientar a correção.

## 🧩 O que foi criado ou alterado

| Arquivo | O que é |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | A skill em si: o roteiro que o agente segue (pedir contexto → identificar a vulnerabilidade → avaliar impacto/probabilidade/severidade → só então corrigir → confirmar a mitigação). Sem respostas prontas: o passo 1 é sempre perguntar contexto. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explicação da skill para humanos: para que serve, por que a ordem dos passos importa, quando ela é acionada. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento nova: vulnerabilidade × ameaça × risco, a tríade CIA (confidencialidade, integridade, disponibilidade) e boas práticas de AppSec. |
| [`agent/persona.md`](agent/persona.md) | Ganhou a seção **"Quando o assunto é segurança"**, explicando que o agente fica mais cauteloso e técnico em conversas de AppSec. |
| [`AGENTS.md`](AGENTS.md) | A skill nova foi registrada na tabela de skills, e `security-basics.md` foi listado na seção "Base de conhecimento". |
| [`lab/app.py`](lab/app.py) | Laboratório local para exercitar a skill: uma rota de login em Flask. O arquivo já está na versão corrigida (consulta parametrizada); a versão vulnerável (concatenação de string) usada na demonstração está documentada abaixo e em `transcripts/`. |

## ▶️ Harness usado: Claude Code

O enunciado do desafio cita o **Hermes** como exemplo de harness (o programa onde o agente roda), mas o próprio [`README.md`](https://github.com/digitalinnovationone/dio-agent#-comece-em-3-passos) do DIO Agent deixa claro que "qualquer harness da lista funciona" — a única exigência real é ler o `AGENTS.md` da pasta. Optei pelo **Claude Code**, harness que já uso no dia a dia: o [`CLAUDE.md`](CLAUDE.md) deste repositório importa o `AGENTS.md` (`@AGENTS.md`), então ao abrir esta pasta no Claude Code ele carrega sozinho a persona e as skills definidas aqui, incluindo a `vulnerability-analysis` nova.

Para reproduzir, de dentro da pasta clonada:

```bash
cd dio-agent-security-mentor
claude            # sessão interativa — ele já assume o DIO Agent
# ou, para rodar um prompt único sem interface:
claude -p "Aja como o DIO Agent especialista em AppSec e analise lab/app.py"
```

## 🧪 Laboratório: SQL Injection (feito e verificado de verdade)

Esta parte foi executada de ponta a ponta nesta máquina, com comandos reais contra um servidor local e uma conversa real com o Claude Code lendo o `AGENTS.md` deste repositório — nada aqui é simulado. As transcrições completas, sem edição, estão em [`transcripts/`](transcripts/README.md).

**1. Código vulnerável** (`lab/app.py`, rota `/login`): a consulta SQL era montada concatenando a entrada do usuário.

```python
query = "SELECT id, username FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
```

**2. Exploração confirmada** rodando o app localmente (`http://127.0.0.1:5000`):

```bash
curl -s -X POST http://127.0.0.1:5000/login \
  --data-urlencode "username=admin' OR '1'='1" \
  --data-urlencode "password=qualquercoisa' OR '1'='1"
# → {"status": "ok", "user_id": 1, "username": "admin"}  — login aceito sem senha correta
```

**3. Conversa real com o agente** (Claude Code lendo `AGENTS.md`, persona e a skill `vulnerability-analysis` deste repositório — transcrição completa em [`transcripts/01-analise-sqli.txt`](transcripts/01-analise-sqli.txt)): pedi para ele agir como especialista em AppSec e analisar `lab/app.py`. Ele identificou a vulnerabilidade, classificou por CWE/MITRE ATT&CK e avaliou o risco:

> **SQL Injection** (CWE-89, OWASP A05 Injection) — **MITRE ATT&CK T1190** (Exploit Public-Facing Application). Impacto: crítico (bypass de login, leitura de dados via `UNION SELECT`). Probabilidade: alta (não exige ferramenta especial). Antes de sugerir a correção, ele perguntou: *"esse app vai rodar só na sua máquina, ou outras pessoas vão conseguir acessá-lo pela rede ou pela nuvem?"*

Respondi que era laboratório local, e só então ele propôs a correção (consulta parametrizada) — transcrição em [`transcripts/02-correcao-sugerida.txt`](transcripts/02-correcao-sugerida.txt).

**4. Correção aplicada**, exatamente como o agente sugeriu:

```python
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
cursor = conn.execute(query, (username, password))
```

**5. Nova varredura**, com os 3 testes que o próprio agente pediu, rodados de verdade contra o servidor local:

```bash
curl -i -X POST http://127.0.0.1:5000/login --data-urlencode "username=admin' --" --data-urlencode "password=x"
# → HTTP 401

curl -s -o /dev/null -w "%{http_code}" -X POST http://127.0.0.1:5000/login --data-urlencode "username='" --data-urlencode "password=x"
# → 401 (sem erro 500)

curl -i -X POST http://127.0.0.1:5000/login -d "username=estudante&password=dio2026"
# → HTTP 200 — login legítimo continua funcionando
```

Reportei os três resultados de volta ao agente, que confirmou a mitigação — transcrição em [`transcripts/03-confirmacao-mitigacao.txt`](transcripts/03-confirmacao-mitigacao.txt).

## 🧪 Teste da skill com um cenário (sem código)

Para confirmar que a skill também vale para infraestrutura, não só código, descrevi ao mesmo agente (mesma sessão): *"Tenho um servidor Ubuntu de laboratório exposto na internet. Como eu deixo ele mais seguro?"*

Em vez de sugerir qualquer comando de firewall, ele explicou por que precisa do contexto primeiro ("uma regra de firewall ou uma mudança no SSH feita sem contexto pode trancar você pra fora") e perguntou o que está exposto hoje — exatamente o comportamento exigido pela skill. Transcrição completa em [`transcripts/04-teste-skill-cenario-servidor.txt`](transcripts/04-teste-skill-cenario-servidor.txt).

## 💡 Melhoria extra

Das ideias sugeridas no desafio, a que ficou incorporada na skill é **padronizar a saída com impacto, probabilidade e severidade**: o Passo 3 do `SKILL.md` exige essa classificação para toda vulnerabilidade encontrada, antes de qualquer correção — tanto no laboratório de SQL Injection quanto em qualquer outro caso que a skill analisar.

## ✅ Checklist do desafio

- [x] `skills/vulnerability-analysis/SKILL.md` tem `name` e `description`, e aparece na tabela de skills do `AGENTS.md`.
- [x] Testes feitos só em código próprio de laboratório (`lab/app.py`, rodado em `127.0.0.1`); nenhum comando foi executado contra infraestrutura real ou de terceiros.
- [x] Todo arquivo citado neste README existe e tem conteúdo.
- [x] Nome do repositório legível, minúsculo e sem acento: `dio-agent-security-mentor`.
- [x] Repositório público na conta do autor.
- [x] Conversa real com o agente, dentro de um harness de verdade (Claude Code lendo `AGENTS.md`), com transcrições genuínas em `transcripts/`.

---

## 🗂️ Estrutura do repositório

```
dio-agent-security-mentor/
├── README.md                          Este guia (documentação do desafio)
├── AGENTS.md                          Definição do agente (lida pelo harness), com a skill nova registrada
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade do agente + seção de AppSec
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md         Vulnerabilidade, ameaça, risco, tríade CIA (novo)
├── skills/
│   ├── vulnerability-analysis/        Skill nova: análise de vulnerabilidades (AppSec)
│   │   ├── SKILL.md
│   │   └── README.md
│   └── ...                            Skills originais do DIO Agent
├── lab/
│   └── app.py                         Laboratório de SQL Injection (vulnerável → corrigido)
├── transcripts/                        Conversas reais com o agente (Claude Code lendo AGENTS.md)
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## 💬 Sobre o DIO Agent original

O DIO Agent foi criado pela [DIO](https://dio.me) para acompanhar estudantes em Bootcamps e Formações. Este repositório é um fork especializado, feito como entrega do desafio de código **"Especializando o DIO Agent"**. Veja o projeto original em [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).

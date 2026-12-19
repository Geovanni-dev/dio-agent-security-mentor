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
| [`lab/app.py`](lab/app.py) | Laboratório local para exercitar a skill: uma rota de login em Flask, com a falha clássica de SQL Injection e, no histórico do repositório, a versão corrigida. |

## 🧪 Laboratório: SQL Injection (feito e verificado de verdade)

Esta parte foi executada de ponta a ponta nesta máquina, com comandos reais contra um servidor local — nada aqui é simulado.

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

Vulnerabilidade: **SQL Injection** (`CWE-89`), ligada à técnica **T1190 — Exploit Public-Facing Application** do [MITRE ATT&CK](https://attack.mitre.org/techniques/T1190/): o atacante explora uma falha de um app exposto para ganhar acesso sem credencial válida. Avaliação de risco: **Impacto Crítico** (bypass total de autenticação) · **Probabilidade Alta** (payload trivial, sem ferramenta especial) · **Severidade Crítica**.

**3. Correção aplicada**: consulta parametrizada, para que a entrada do usuário nunca vire parte do texto do comando SQL.

```python
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
cursor = conn.execute(query, (username, password))
```

**4. Nova varredura confirmando a mitigação:**

```bash
# login legítimo: continua funcionando
curl -s -X POST http://127.0.0.1:5000/login -d "username=admin&password=troque-123"
# → {"status": "ok", "user_id": 1, "username": "admin"}

# mesmo payload de injeção: agora falha como deveria
curl -s -X POST http://127.0.0.1:5000/login \
  --data-urlencode "username=admin' OR '1'='1" --data-urlencode "password=...' OR '1'='1"
# → HTTP 401 {"status": "erro", "mensagem": "usuário ou senha inválidos"}
```

O raciocínio acima (pedir contexto → nomear a vulnerabilidade com CWE/MITRE ATT&CK → avaliar impacto/probabilidade/severidade → só então corrigir → confirmar a mitigação) segue exatamente o roteiro de `skills/vulnerability-analysis/SKILL.md`.

## ⚠️ Sobre rodar isso dentro do Hermes (pendência transparente)

O desafio pede para rodar o agente especializado dentro de um harness — o enunciado cita o **Hermes** — e documentar a conversa real com ele, com prints da interação.

Nesta sessão, **a instalação automatizada do Hermes foi bloqueada pelo classificador de segurança do Claude Code**: o instalador oficial (`hermesagent.com/install.sh`) monta um agente com capacidades de background/gateway (mensageria, serviço em segundo plano), e isso foi tratado como uma ação que exige aprovação explícita do usuário, não automática — corretamente, já que é uma mudança de sistema não trivial. Por isso, a análise de SQL Injection documentada acima foi conduzida de forma direta (lendo e aplicando `AGENTS.md`, `agent/persona.md` e a skill nova), e **não** dentro de uma sessão real do Hermes — então não há prints genuínos de chat para incluir aqui ainda. Preferi deixar isso explícito a fabricar capturas de tela de uma conversa que não aconteceu dessa forma.

Para completar essa parte com o Hermes de verdade:

```bash
curl -fsSL https://hermesagent.com/install.sh -o install_hermes.sh
less install_hermes.sh   # revise antes de rodar, como qualquer script baixado da internet
bash install_hermes.sh
source ~/.bashrc
```

Depois, dentro da pasta deste repositório:

```bash
cd dio-agent-security-mentor
hermes   # ou: hermes --tui
```

Na primeira execução, escolha um modelo com `hermes model` (há um modo gratuito sem conta, `nous/welcome`, disponível uma vez por usuário do sistema operacional, além de login via Nous Portal ou chave de API de outro provedor). O Hermes carrega o `AGENTS.md` da pasta automaticamente a partir do diretório atual. Pré-requisitos: `git`, `curl`, `tar` e utilitários SHA-256 (o instalador cuida do resto, incluindo Python e Node.js via `uv`); no Fedora, `libatomic` normalmente já está presente.

Com o Hermes rodando, basta colar o conteúdo de `lab/app.py` e pedir para o agente analisar como especialista em AppSec — a skill `vulnerability-analysis` deve conduzir a mesma sequência descrita acima, e dá pra capturar os prints reais da conversa para adicionar numa pasta `images/`.

## 💡 Melhoria extra

Das ideias sugeridas no desafio, a que ficou incorporada na skill é **padronizar a saída com impacto, probabilidade e severidade**: o Passo 3 do `SKILL.md` exige essa classificação para toda vulnerabilidade encontrada, antes de qualquer correção — tanto no laboratório de SQL Injection quanto em qualquer outro caso que a skill analisar.

## ✅ Checklist do desafio

- [x] `skills/vulnerability-analysis/SKILL.md` tem `name` e `description`, e aparece na tabela de skills do `AGENTS.md`.
- [x] Testes feitos só em código próprio de laboratório (`lab/app.py`, rodado em `127.0.0.1`); nenhum comando foi executado contra infraestrutura real ou de terceiros.
- [x] Todo arquivo citado neste README existe e tem conteúdo.
- [x] Nome do repositório legível, minúsculo e sem acento: `dio-agent-security-mentor`.
- [x] Repositório público na conta do autor.
- [ ] Conversa real dentro do Hermes com prints genuínos — pendente de instalação do harness (ver seção acima).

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
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## 💬 Sobre o DIO Agent original

O DIO Agent foi criado pela [DIO](https://dio.me) para acompanhar estudantes em Bootcamps e Formações. Este repositório é um fork especializado, feito como entrega do desafio de código **"Especializando o DIO Agent"**. Veja o projeto original em [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).

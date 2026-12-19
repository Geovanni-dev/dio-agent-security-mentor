# Transcrições reais da conversa com o agente

Saída real e sem edição do **Claude Code** (o harness usado neste desafio) rodando dentro da pasta deste repositório, onde ele carrega `CLAUDE.md` → `AGENTS.md` automaticamente e assume a persona e a skill `vulnerability-analysis` definidas aqui. Nenhum texto foi reescrito; só foram cortadas linhas de log irrelevantes da ferramenta.

Comandos usados (rodados na raiz do repositório clonado):

```bash
# 1) análise inicial do lab/app.py com a versão vulnerável (SQL Injection)
claude -p "Aja como o DIO Agent especialista em AppSec (...). Analise o arquivo lab/app.py ..."

# 2) continuando a mesma sessão (claude -c -p), pedindo a correção
claude -c -p "É só um laboratório local (...). Pode me mostrar a correção ..."

# 3) depois de aplicar a correção e testar de verdade com curl, reportando o resultado
claude -c -p "Apliquei a correção (...). Pode confirmar se a falha foi mitigada?"

# 4) teste da skill com um cenário de infraestrutura, sem código
claude -c -p "Mudando de assunto: tenho um servidor Ubuntu de laboratório exposto na internet ..."
```

| Arquivo | Etapa do desafio |
|---|---|
| [`01-analise-sqli.txt`](01-analise-sqli.txt) | Identificação da falha (SQL Injection, CWE-89, MITRE ATT&CK T1190) na versão vulnerável de `lab/app.py` |
| [`02-correcao-sugerida.txt`](02-correcao-sugerida.txt) | Correção proposta pelo agente (consulta parametrizada) |
| [`03-confirmacao-mitigacao.txt`](03-confirmacao-mitigacao.txt) | Nova varredura depois da correção aplicada e testada com `curl` |
| [`04-teste-skill-cenario-servidor.txt`](04-teste-skill-cenario-servidor.txt) | Teste da skill com um cenário descrito (sem código): confirma que o agente pede contexto antes de sugerir qualquer comando |

Entre os passos 1 e 2/3, o arquivo `lab/app.py` foi temporariamente revertido para a versão vulnerável (concatenação de string) só para a demonstração, e depois restaurado para a versão corrigida (consulta parametrizada) que está no repositório — veja o histórico de commits.

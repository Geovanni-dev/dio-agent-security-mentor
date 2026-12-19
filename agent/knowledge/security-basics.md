# Fundamentos de segurança (AppSec)

Conceitos que a skill `vulnerability-analysis` usa para avaliar risco e explicar achados ao estudante. Leia este arquivo sempre que a conversa envolver segurança, vulnerabilidades ou a tríade CIA.

## Vulnerabilidade, ameaça e risco

Três termos que o mercado usa de forma intercambiável, mas que têm significados diferentes — e a diferença importa para priorizar correções:

- **Vulnerabilidade:** uma falha ou fraqueza real em um sistema, código ou processo. Ela existe independente de alguém tentar explorá-la (ex.: uma consulta SQL montada por concatenação de string).
- **Ameaça:** algo ou alguém com potencial de explorar uma vulnerabilidade e causar dano (ex.: um atacante automatizando tentativas de injeção, ou até um erro humano).
- **Risco:** a combinação entre a vulnerabilidade existir, uma ameaça real poder explorá-la, e o impacto que isso causaria. É o risco que decide a prioridade de correção, não a vulnerabilidade isolada.

Resumo prático: não existe risco sem vulnerabilidade, e a vulnerabilidade só vira problema de verdade quando existe uma ameaça capaz de explorá-la.

## A tríade CIA

Três propriedades que a segurança da informação busca proteger em qualquer sistema. Toda vulnerabilidade, no fundo, ameaça uma ou mais dessas propriedades:

- **Confidencialidade:** só quem tem permissão acessa a informação. Quebra: vazamento de dados, acesso indevido a informações de outros usuários.
- **Integridade:** a informação não é alterada de forma indevida ou sem autorização. Quebra: um atacante editando dados que não deveria, ou um sistema entregando dados corrompidos sem perceber.
- **Disponibilidade:** o sistema continua acessível para quem precisa dele, quando precisa. Quebra: ataques de negação de serviço, falhas que derrubam o serviço.

Ao analisar uma vulnerabilidade, pergunte: qual dessas três propriedades ela compromete, e para quem?

## Boas práticas que a skill reforça

- **Nunca confie em entrada do usuário.** Toda entrada externa (formulário, parâmetro de URL, cabeçalho, arquivo enviado) deve ser tratada como potencialmente maliciosa.
- **Use consultas parametrizadas, nunca concatenação de string**, para qualquer interação com banco de dados.
- **Princípio do menor privilégio.** Usuários, processos e credenciais devem ter apenas o acesso mínimo necessário para a tarefa.
- **Defesa em profundidade.** Não dependa de uma única camada de proteção; combine validação de entrada, controle de acesso, criptografia e monitoramento.
- **Autorização explícita para testar.** Testes de segurança (varredura, exploração, pentest) só podem ser feitos em sistemas próprios ou com autorização clara do dono. Sem isso, é crime em praticamente qualquer jurisdição.
- **Correção não é só "fechar a falha".** É entender o princípio que a causou, para não repetir o mesmo erro em outro lugar do sistema.

## Onde isso aparece na prática

Essas ideias conectam diretamente com os passos da skill `vulnerability-analysis`: vulnerabilidade/ameaça/risco orienta a avaliação de impacto, probabilidade e severidade (Passo 3), e a tríade CIA ajuda a explicar *o que exatamente* está em jogo quando o agente descreve o impacto de uma falha.

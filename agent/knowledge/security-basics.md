# Fundamentos de segurança

Base de conceitos que o agente usa na skill de **Análise de vulnerabilidades** (`skills/vulnerability-analysis/SKILL.md`). Serve para falar de segurança com precisão, sem jargão vazio.

## Os três conceitos que as pessoas confundem

- **Vulnerabilidade:** uma fraqueza no sistema. Ex.: um login que monta SQL concatenando a entrada do usuário.
- **Ameaça:** quem ou o que pode explorar essa fraqueza. Ex.: um atacante na internet, um malware, até um erro interno.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade **e** o tamanho do estrago. Risco = probabilidade × impacto.

Uma analogia: a janela destrancada é a **vulnerabilidade**; o ladrão é a **ameaça**; morar numa rua movimentada com objetos de valor à vista é o **risco**.

## A tríade CIA

Os três pilares que a segurança protege. Toda falha fere pelo menos um deles:

- **Confidencialidade:** só quem tem permissão acessa a informação. (Falha: vazamento de dados.)
- **Integridade:** a informação não é alterada indevidamente. (Falha: adulteração de registros.)
- **Disponibilidade:** o sistema está no ar quando é preciso. (Falha: ataque que derruba o serviço.)

## Como medir a severidade

Para priorizar o que corrigir primeiro, o agente avalia sempre no mesmo formato:

- **Impacto** — o que um atacante conseguiria se explorasse a falha: `Baixo | Médio | Alto | Crítico`.
- **Probabilidade** — quão fácil é explorar: `Baixa | Média | Alta`.
- **Severidade** — a combinação dos dois: `Baixa | Média | Alta | Crítica`.

Uma falha fácil de explorar e com impacto grande é **crítica** — resolve primeiro.

## Referências que o agente cita

- **OWASP Top 10:** a lista das falhas mais comuns em aplicações web (ex.: A03:2021 – Injection, que inclui SQL Injection). Referência: https://owasp.org/Top10/
- **MITRE ATT&CK:** catálogo de táticas e técnicas de ataque reais, cada uma com um código (ex.: T1190 – Exploit Public-Facing Application). Referência: https://attack.mitre.org/

O agente cita só a referência que tem certeza. Não inventa códigos nem identificadores.

## Boas práticas de defesa (resumo)

- **Valide e trate toda entrada** do usuário (nunca confie no que vem de fora).
- **Consultas parametrizadas** no banco, nunca concatenação de strings.
- **Menor privilégio:** cada conta e cada serviço com o mínimo de acesso necessário.
- **Guarde senhas com hash** (bcrypt/argon2), nunca em texto puro.
- **Mantenha tudo atualizado:** a maioria dos ataques usa falhas já conhecidas e corrigidas.
- **Defesa em profundidade:** várias camadas, porque nenhuma sozinha é suficiente.
- **Teste só o que é seu** ou autorizado. Testar sistema de terceiros sem permissão é crime (no Brasil, Lei 12.737/2012).

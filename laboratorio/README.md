# Laboratório de teste — SQL Injection

Esta pasta tem o código usado para testar a skill **Análise de vulnerabilidades** do agente. É código de laboratório, feito para rodar **só na sua máquina**.

| Arquivo | O que é |
|---|---|
| `app_vulneravel.py` | Login **propositalmente vulnerável**: monta o SQL concatenando a entrada do usuário. |
| `app_seguro.py` | A **correção**: a mesma função com consulta **parametrizada**. |

## Como foi usado no desafio

1. Pedi ao DIO Agent, agora especializado em AppSec, para analisar o `app_vulneravel.py`.
2. O agente identificou o **SQL Injection**, explicou por que a concatenação é perigosa, classificou o risco (impacto/probabilidade/severidade) e citou a referência do MITRE ATT&CK.
3. Troquei pelo `app_seguro.py` (consulta parametrizada) e pedi uma nova análise, para confirmar que a falha foi **mitigada**.

## Rodando

```bash
python3 laboratorio/app_vulneravel.py
python3 laboratorio/app_seguro.py
```

> ⚠️ Teste apenas em código e ambientes seus, de laboratório. Nunca contra sistemas de terceiros.

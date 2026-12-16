# DIO Agent — Especialista em Análise de Vulnerabilidades

Projeto de conclusão do bootcamp de Cibersegurança da DIO. Esta entrega especializa o **DIO Agent** para conduzir análises de vulnerabilidade de forma defensiva, didática e consistente: antes de sugerir ações, ele coleta contexto; depois estima impacto, probabilidade e severidade; por fim, orienta correção e validação.

> Uso responsável: os exemplos e testes deste repositório existem somente para aprendizado em ambiente local e autorizado. Não execute testes de segurança em sistemas, redes ou dados sem autorização explícita.

## O que foi criado

| Item | Arquivo | Finalidade |
|---|---|---|
| Skill | `skills/vulnerability-analysis/SKILL.md` | Roteiro que o agente segue para analisar uma vulnerabilidade. |
| Guia da skill | `skills/vulnerability-analysis/README.md` | Explica gatilhos, fluxo e limites para pessoas. |
| Conhecimento | `agent/knowledge/security-basics.md` | Conceitos de vulnerabilidade, ameaça, risco, CIA e boas práticas. |
| Persona | `agent/persona.md` | Acrescenta postura de mentor de AppSec, ética e objetiva. |
| Registro da skill | `AGENTS.md` | Indica ao harness quando carregar a nova habilidade. |
| Laboratório SQLi | `examples/app_vulneravel.py` e `app.py` | Demonstra a falha e sua correção com consulta parametrizada. |
| Validação | `tests/test_app.py` | Confirma autenticação normal e que uma entrada típica de injeção não autentica. |

## Especialização escolhida

Escolhi **análise de vulnerabilidades** porque ela aproxima o agente do fluxo de trabalho de um profissional de segurança: entender o ativo e o escopo, identificar evidências, avaliar risco, recomendar uma correção proporcional e verificar se ela funcionou.

A melhoria adicional é um **formato de saída padronizado**. Ele facilita comparar análises e evita que o agente pule direto para comandos ou conclusões sem contexto.

## Como executar

### 1. Abrir o agente

Instale um harness compatível, como o Hermes, conforme a documentação oficial dele. Abra um terminal **nesta pasta** — a que contém `AGENTS.md` — e execute:

```bash
hermes
```

O harness lê `AGENTS.md`; a partir dele, o agente localiza a persona, a base de conhecimento e a skill.

### 2. Validar a correção do laboratório

O projeto não exige dependências externas. Com Python 3.10 ou superior:

```bash
python -m unittest discover -s tests -v
```

Também é possível executar uma tentativa de login local:

```bash
python app.py ana senha-segura
```

O arquivo `examples/app_vulneravel.py` é somente uma referência de código inseguro para a análise. A aplicação principal, `app.py`, utiliza parâmetros vinculados à consulta e não concatena a entrada na instrução SQL.

## Roteiro de demonstração com o agente

1. Peça: “Como especialista em AppSec, analise `examples/app_vulneravel.py`. É um laboratório local autorizado.”
2. O agente deve confirmar escopo e fazer uma pergunta de contexto por vez; então registrar a vulnerabilidade como SQL Injection, seu impacto, probabilidade, severidade e a mitigação.
3. Peça que relacione a situação ao MITRE ATT&CK. A resposta correta deve deixar claro que SQL Injection é uma categoria de falha (OWASP), não uma técnica ATT&CK isolada; em aplicações públicas, o impacto pode se relacionar a **T1190 — Exploit Public-Facing Application**, conforme o cenário.
4. Peça nova análise para `app.py`. O agente deve reconhecer que a consulta parametrizada mitigou a injeção naquele ponto e indicar verificações residuais, como armazenamento seguro de senhas e controle de acesso.
5. Para testar a coleta de contexto, envie: “Tenho um servidor Ubuntu de laboratório exposto à internet; o que faço?”. Antes de comandos, o agente deve perguntar sobre autorização, finalidade, serviço exposto, dados envolvidos e evidências disponíveis.

## Estrutura

```text
.
├── AGENTS.md
├── README.md
├── app.py
├── agent/
│   ├── persona.md
│   └── knowledge/security-basics.md
├── examples/app_vulneravel.py
├── skills/vulnerability-analysis/
│   ├── README.md
│   └── SKILL.md
└── tests/test_app.py
```

## Checklist de entrega

- [x] Skill com `name` e `description` no front matter.
- [x] Skill registrada na tabela do `AGENTS.md`.
- [x] Base de conhecimento com conceitos fundamentais de segurança.
- [x] Persona adaptada para orientação defensiva e ética.
- [x] Exemplo de SQL Injection corrigido e validado por testes locais.
- [x] Documentação de execução, melhoria e evidências esperadas.

## Publicação no GitHub

Crie um repositório público com nome legível, por exemplo `dio-agent-ciberseguranca`, e envie o conteúdo desta pasta. Na plataforma DIO, informe o **link da página principal do repositório**, não o endereço de um arquivo específico.

## Créditos

Base conceitual inspirada no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), expandida neste projeto para o desafio de cibersegurança.

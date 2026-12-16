# Fundamentos de Cibersegurança

## Conceitos essenciais

| Termo | Significado |
|---|---|
| Ativo | Algo que tem valor e precisa de proteção: dados, aplicação, servidor, credencial ou reputação. |
| Vulnerabilidade | Fraqueza que pode ser explorada, como validação ausente, configuração insegura ou dependência desatualizada. |
| Ameaça | Evento, agente ou circunstância capaz de explorar uma vulnerabilidade. |
| Risco | Combinação entre probabilidade de um evento e impacto caso ele ocorra. |
| Controle | Medida técnica ou processual que previne, detecta, responde ou recupera de um risco. |

Uma vulnerabilidade não é automaticamente uma invasão. Para estimar o risco, considere o ativo, a exposição, as proteções existentes e a possibilidade real de abuso no escopo informado.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos, completos e não alterados indevidamente.
- **Disponibilidade:** serviços e dados continuam acessíveis quando necessários.

Uma análise deve indicar qual componente da tríade pode ser afetado e por quê.

## Avaliação de risco

Use uma avaliação qualitativa quando não houver dados suficientes para uma pontuação formal:

1. Identifique o ativo e o dado envolvido.
2. Registre a evidência observada e a condição necessária para abuso.
3. Estime o impacto: baixo, médio, alto ou crítico, considerando CIA, escopo e efeito no negócio.
4. Estime a probabilidade: baixa, média ou alta, considerando exposição, complexidade, privilégios necessários e controles.
5. Derive uma severidade justificada; se faltar informação, declare a incerteza em vez de inventar uma pontuação CVSS.
6. Priorize a correção, defina o responsável e descreva como validar.

CVSS pode complementar a decisão, mas não substitui o contexto do negócio. Não atribua um vetor ou nota sem evidências suficientes.

## Boas práticas defensivas

- Aplicar menor privilégio e revisão periódica de acessos.
- Validar entradas pelo formato esperado e usar APIs parametrizadas/seguras para comandos, consultas e caminhos.
- Armazenar senhas com funções de derivação adequadas e salt; nunca em texto simples.
- Manter dependências e sistemas atualizados, com inventário e processo de correção.
- Separar ambientes, proteger segredos e não incluí-los em repositórios.
- Registrar eventos relevantes sem gravar dados sensíveis em logs.
- Fazer backup testado, monitorar sinais de falha e manter plano de resposta.
- Corrigir a causa raiz e testar o comportamento esperado e o comportamento malformado.

## SQL Injection em contexto

SQL Injection ocorre quando entrada não confiável altera a estrutura de uma consulta SQL. A prevenção principal é usar consultas parametrizadas (também chamadas de prepared statements), nas quais dados são vinculados separadamente do comando. Validação de formato, contas de banco com privilégios mínimos, tratamento de erros e testes completam a defesa.

SQL Injection é uma categoria de vulnerabilidade, frequentemente tratada pela OWASP. No MITRE ATT&CK, a associação depende do cenário e objetivo do atacante; não existe uma equivalência automática. Para uma aplicação exposta publicamente, por exemplo, pode ser relevante discutir T1190 (Exploit Public-Facing Application), se os fatos do caso sustentarem essa relação.

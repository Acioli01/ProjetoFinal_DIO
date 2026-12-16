# Fundamentos de segurança

## Conceitos

- Vulnerabilidade: fraqueza que pode ser explorada, como uma consulta SQL construída com entrada não confiável.
- Ameaça: agente, evento ou circunstância capaz de causar dano.
- Risco: possibilidade de uma ameaça explorar uma vulnerabilidade e gerar consequências, considerando a probabilidade e o impacto.

## Tríade CIA

- Confidencialidade: somente pessoas autorizadas acessam as informações.
- Integridade: as informações permanecem corretas e protegidas contra alterações indevidas.
- Disponibilidade: sistemas e dados estão acessíveis quando necessários.

## Avaliação simples de risco

| Valor | Impacto | Probabilidade |
| --- | --- | --- |
| 1 | Dano limitado, sem dados sensíveis ou interrupção relevante | Pouca exposição e controles eficazes |
| 2 | Dano relevante, porém restrito | Exposição parcial ou controles insuficientes |
| 3 | Dano grave, como acesso indevido a dados sensíveis ou serviço crítico | Entrada facilmente alcançável, sem controles eficazes |

Severidade = impacto × probabilidade.

| Pontuação | Nível |
| --- | --- |
| 1–2 | Baixa |
| 3–4 | Média |
| 6 | Alta |
| 9 | Crítica |

É uma matriz qualitativa didática, não uma pontuação CVSS. Não invente números sem contexto. Uma falha em laboratório isolado não tem necessariamente o mesmo risco que em produção.

## Boas práticas

- Usar consultas parametrizadas no banco de dados.
- Validar entradas conforme as regras de negócio, sem depender disso como única defesa.
- Armazenar senhas com algoritmos apropriados, sal único e parâmetros seguros.
- Aplicar menor privilégio, atualizações e autenticação multifator quando disponível.
- Manter backups, monitoramento e registros sem dados sensíveis.
- Limitar exposição de serviços e revisar configurações antes da produção.
- Realizar testes somente em ativos autorizados, evitando ações destrutivas.

## Referências

- [MITRE CWE-89 — SQL Injection](https://cwe.mitre.org/data/definitions/89.html): identifica a fraqueza de construção insegura de SQL.
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/): técnica de exploração de aplicação exposta publicamente para acesso inicial; não se aplica automaticamente a todo caso de SQL Injection.
- [OWASP — SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).

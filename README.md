# DIO Agent — mentor de cibersegurança

Projeto para o desafio da DIO de especialização de um agente de IA. O objetivo é ensinar o agente a analisar vulnerabilidades de forma defensiva, explicando o contexto, os riscos e as correções antes de recomendar ações. Não há treinamento de modelo: a especialização acontece por instruções Markdown.

## Arquivos

| Arquivo | Função |
| --- | --- |
| [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Roteiro de análise de vulnerabilidades |
| [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Explicação da skill |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Conceitos de segurança, CIA e matriz de risco |
| [agent/persona.md](agent/persona.md) | Persona de mentor defensivo |
| [AGENTS.md](AGENTS.md) | Registro da skill e da base de conhecimento |
| [examples/antes/app.py](examples/antes/app.py) | Exemplo inicial de login inseguro para revisão estática |
| [app.py](app.py) | Login corrigido com consulta parametrizada |
| [tests/test_app.py](tests/test_app.py) | Testes locais da versão corrigida |
| [docs/validacao.md](docs/validacao.md) | Análise, comparação e roteiro de conversas |
| [docs/resultados.txt](docs/resultados.txt) | Resultado dos testes executados |
| [docs/integracao.md](docs/integracao.md) | Como acrescentar a extensão ao projeto oficial |
| [images/](images/) | Pasta para evidências reais |
| [ENTREGA.md](ENTREGA.md) | Instruções para publicação |

## Como executar

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs) e configure um provedor de modelo conforme a instalação. Não publique tokens ou chaves.
2. Use a pasta que contém `AGENTS.md`. Se recebeu o pacote de extensão, integre-o à base original conforme [docs/integracao.md](docs/integracao.md). Abra a pasta integrada no VS Code.
3. No terminal dessa pasta, execute:

```bash
hermes
```

4. Envie os três pedidos descritos em [docs/validacao.md](docs/validacao.md) e registre as respostas reais. O agente deve perguntar quando faltar contexto.
5. Em outro terminal, execute os testes locais (Python 3, sem bibliotecas externas):

```bash
python app.py
python -m unittest discover -s tests -v
```

## Melhoria escolhida

A análise tem um formato padronizado com impacto, probabilidade, severidade, correção e validação. O cálculo é uma matriz didática simples de 1 a 3 para cada fator, não uma pontuação CVSS. Isso facilita comparar riscos sem perder o contexto.

## Resultado e limitações

O exemplo inseguro foi revisado estaticamente e o corrigido foi submetido a quatro testes locais. A execução do Hermes e as capturas de tela ainda precisam ser realizadas pelo estudante; não são apresentadas como evidências já obtidas. Todos os exemplos são locais, com dados fictícios e sem ataques a terceiros. O login é apenas didático, não adequado à produção.

## Referências

- [DIO Agent original](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent](https://hermes-agent.nousresearch.com/docs)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
- [SQLite em Python](https://docs.python.org/3/library/sqlite3.html)

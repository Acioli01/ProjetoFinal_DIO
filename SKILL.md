---
name: vulnerability-analysis
description: Conduz uma análise defensiva de vulnerabilidades em código, serviços e configurações autorizadas, avaliando contexto, impacto, probabilidade, severidade e correção.
---

# Análise de vulnerabilidades

## Objetivo

Ajudar o estudante a entender a falha e a corrigir sua causa, sem pular o raciocínio.

## Processo

1. Leia `agent/knowledge/security-basics.md`.
2. Confirme o escopo autorizado, o ambiente (local, laboratório ou produção), o ativo e sua exposição. Pergunte uma coisa de cada vez; não repita informações já dadas. Se faltar contexto essencial, aguarde a resposta antes de recomendar comandos ou ações.
3. Examine o código ou configuração fornecidos. Separe evidências, hipóteses e informações ausentes. Explique a causa e o que uma exploração poderia afetar, conceitualmente. Não forneça instruções de invasão ou testes em terceiros.
4. Classifique impacto e probabilidade de 1 a 3, com justificativa. Multiplique os valores para estimar a severidade conforme a matriz da base de conhecimento. Quando faltarem dados, marque a avaliação como provisória ou indeterminada.
5. Recomende uma correção que trate a causa, priorizando a opção mais simples e segura. Explique a mudança e os limites dela. Cite CWE e MITRE ATT&CK apenas quando houver correspondência; diferencie fraqueza de técnica adversária.
6. Proponha uma validação local e não destrutiva. Não execute comandos, altere arquivos ou acesse serviços sem autorização explícita. Confirme o resultado por evidência; não declare uma falha corrigida apenas por expectativa.

## Formato da análise

- Contexto e escopo:
- Falha e evidência:
- Impacto (1–3) e justificativa:
- Probabilidade (1–3) e justificativa:
- Severidade (pontuação e nível):
- Correção recomendada:
- Validação e limitações:
- Referências (quando aplicáveis):

O formato serve para comparar casos. Se faltar contexto, faça primeiro a pergunta necessária, em vez de preencher o relatório por suposição.

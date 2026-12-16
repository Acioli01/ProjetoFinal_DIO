# Integração com o DIO Agent oficial

1. Baixe ou clone https://github.com/digitalinnovationone/dio-agent.
2. Extraia o ZIP da especialização em outra pasta.
3. No terminal, dentro da pasta extraída, execute `python integrar.py "CAMINHO_DO_DIO_AGENT"` (substitua pelo caminho real). Use `python3` se necessário.
4. O integrador acrescenta a linha à tabela de skills de `AGENTS.md`, registra o conhecimento, acrescenta a seção à persona, copia os exemplos e preserva o README original em `docs/readme-base.md`.
5. Abra a pasta do DIO Agent, confira os arquivos e rode os testes. Não execute o integrador sobre um projeto com alterações próprias sem revisar e fazer backup.

## Alternativa manual

Copie as pastas e arquivos novos sem substituir as skills existentes. Em `AGENTS.md`, acrescente à seção de conhecimento o item:

- `agent/knowledge/security-basics.md`: fundamentos de segurança e avaliação de risco.

Na tabela já existente, insira:

```markdown
| Análise de vulnerabilidades | deseja avaliar ou corrigir uma falha em código, serviço ou configuração | `skills/vulnerability-analysis/SKILL.md` |
```

Acrescente apenas a seção de especialização do `agent/persona.md` entregue à persona original. Preserve o README oficial antes de substituir pelo README deste projeto. Copie também `app.py`, `examples/`, `tests/`, os documentos novos de `docs/`, `images/` e `ENTREGA.md`.

O ZIP contém a extensão e uma configuração mínima independente, não uma cópia integral do repositório oficial. O download da base deve ser feito no computador do estudante.

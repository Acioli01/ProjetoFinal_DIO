"""Acrescenta a especialização a uma cópia do DIO Agent original."""
import shutil
import sys
from pathlib import Path

ORIGEM = Path(__file__).resolve().parent


def integrar(destino):
    destino = Path(destino).resolve()
    if destino == ORIGEM:
        raise ValueError("Escolha a pasta do DIO Agent original, não esta pasta.")
    agents = destino / "AGENTS.md"
    persona = destino / "agent/persona.md"
    if not agents.is_file() or not persona.is_file():
        raise ValueError("Pasta base inválida: AGENTS.md ou agent/persona.md ausente.")
    texto = agents.read_text(encoding="utf-8")
    if "## Skills" not in texto or "## Base de conhecimento" not in texto:
        raise ValueError("Estrutura do AGENTS.md mudou. Consulte docs/integracao.md.")
    linha = next(l for l in (ORIGEM / "AGENTS.md").read_text(encoding="utf-8").splitlines()
                 if l.startswith("| Análise de vulnerabilidades"))
    conhecimento = "- `agent/knowledge/security-basics.md`: fundamentos de segurança e avaliação de risco."
    if "agent/knowledge/security-basics.md" not in texto:
        texto = texto.replace("## Base de conhecimento", "## Base de conhecimento\n\n" + conhecimento, 1)
    if "skills/vulnerability-analysis/SKILL.md" not in texto:
        linhas = texto.splitlines()
        inicio = linhas.index("## Skills")
        fim = next((i for i in range(inicio + 1, len(linhas)) if linhas[i].startswith("## ")), len(linhas))
        tabela = [i for i in range(inicio + 1, fim) if linhas[i].strip().startswith("|")]
        if len(tabela) < 3:
            raise ValueError("Tabela de skills não encontrada. Consulte docs/integracao.md.")
        linhas.insert(tabela[-1] + 1, linha)
        texto = "\n".join(linhas) + "\n"
    p = persona.read_text(encoding="utf-8")
    titulo = "## Especialização em cibersegurança"
    trecho = (ORIGEM / "agent/persona.md").read_text(encoding="utf-8").split(titulo, 1)[1]
    if titulo not in p:
        p = p.rstrip() + "\n\n" + titulo + trecho
    arquivos = ["skills/vulnerability-analysis/SKILL.md", "skills/vulnerability-analysis/README.md",
                "agent/knowledge/security-basics.md", "app.py", "examples/antes/app.py",
                "tests/test_app.py", "docs/validacao.md", "docs/integracao.md", "docs/resultados.txt",
                "images/README.md", "ENTREGA.md", "README.md"]
    for nome in arquivos:
        fonte = ORIGEM / nome
        if not fonte.is_file():
            raise ValueError(f"Arquivo de origem ausente: {nome}")
    # Preserva o README oficial antes de colocar o README da especialização.
    original = destino / "README.md"
    backup = destino / "docs/readme-base.md"
    if original.is_file() and not backup.exists():
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(original, backup)
    for nome in arquivos:
        saida = destino / nome
        saida.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ORIGEM / nome, saida)
    agents.write_text(texto, encoding="utf-8")
    persona.write_text(p, encoding="utf-8")
    print("Especialização integrada:", destino)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit('Uso: python integrar.py "caminho/do/dio-agent"')
    integrar(sys.argv[1])

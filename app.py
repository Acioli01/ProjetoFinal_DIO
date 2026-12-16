"""Amostra deliberadamente vulnerável para revisão estática local.
Não disponibilizar como serviço. Não usa rede nem banco real.
"""


def login(conexao, usuario, senha):
    # ERRO: mistura dados fornecidos pelo usuário com o texto SQL.
    consulta = f"SELECT 1 FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    return conexao.execute(consulta).fetchone() is not None

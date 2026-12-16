import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import criar_banco, login


class TestLogin(unittest.TestCase):
    def setUp(self):
        self.banco = criar_banco()
        self.addCleanup(self.banco.close)

    def test_login_valido(self):
        self.assertTrue(login(self.banco, "aluno", "senha-ficticia"))

    def test_senha_incorreta(self):
        self.assertFalse(login(self.banco, "aluno", "incorreta"))

    def test_usuario_inexistente(self):
        self.assertFalse(login(self.banco, "visitante", "senha-ficticia"))

    def test_nome_com_apostrofo(self):
        self.assertTrue(login(self.banco, "D'Avila", "senha-teste"))


if __name__ == "__main__":
    unittest.main(verbosity=2)

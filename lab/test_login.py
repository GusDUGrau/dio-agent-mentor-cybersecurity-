import unittest

from app import criar_banco, login


class TesteLogin(unittest.TestCase):
    def setUp(self):
        self.banco = criar_banco()

    def test_login_correto(self):
        self.assertTrue(login(self.banco, "ana", "senha-de-teste"))

    def test_senha_errada(self):
        self.assertFalse(login(self.banco, "ana", "errada"))

    def test_injecao_no_usuario(self):
        self.assertFalse(login(self.banco, "ana' --", "qualquer"))

    def test_injecao_na_senha(self):
        self.assertFalse(login(self.banco, "ana", "' OR '1'='1"))


if __name__ == "__main__":
    unittest.main()

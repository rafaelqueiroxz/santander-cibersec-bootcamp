import unittest

from app import autenticar, criar_banco


class TesteAutenticacaoParametrizada(unittest.TestCase):
    def setUp(self) -> None:
        self.conexao = criar_banco()

    def tearDown(self) -> None:
        self.conexao.close()

    def test_credenciais_validas_sao_aceitas(self) -> None:
        self.assertTrue(autenticar(self.conexao, "ana", "senha-segura"))

    def test_entrada_de_injecao_nao_autentica(self) -> None:
        entrada_malformada = "' OR '1'='1' --"
        self.assertFalse(autenticar(self.conexao, entrada_malformada, "qualquer"))

    def test_credenciais_invalidas_sao_rejeitadas(self) -> None:
        self.assertFalse(autenticar(self.conexao, "ana", "senha-incorreta"))


if __name__ == "__main__":
    unittest.main()

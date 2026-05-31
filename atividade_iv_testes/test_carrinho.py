import unittest

from carrinho import CarrinhoDeCompras, Produto


class TestCarrinhoDeCompras(unittest.TestCase):
	def setUp(self):
		self.carrinho = CarrinhoDeCompras()

	def test_calcular_total_sem_desconto(self):
		self.carrinho.adicionar_produto(Produto("Teclado Mecanico", 150.00))
		self.carrinho.adicionar_produto(Produto("Mouse Gamer", 100.00))

		self.assertEqual(self.carrinho.calcular_total(), 250.00)

	def test_calcular_total_com_desconto_automatico(self):
		self.carrinho.adicionar_produto(Produto("Monitor Mini LED", 600.00))

		self.assertEqual(self.carrinho.calcular_total(), 540.00)


if __name__ == '__main__':
	unittest.main()
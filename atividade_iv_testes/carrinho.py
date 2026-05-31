class Produto:
	def __init__(self, nome: str, preco: float):
		self.nome = nome
		self.preco = preco


class CarrinhoDeCompras:
	def __init__(self):
		self.itens = []

	def adicionar_produto(self, produto: Produto):
		self.itens.append(produto)

	def calcular_total(self) -> float:
		total = sum(item.preco for item in self.itens)

		# Regra de negocio: desconto automatico de 10% para compras acima de R$ 500.
		if total > 500.0:
			total = total * 0.90

		return round(total, 2)
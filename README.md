# Atividades Formativas - Qualidade de Software

Repositório destinado ao envio das atividades práticas da disciplina de Qualidade de Software do curso de Análise e Desenvolvimento de Sistemas (5ºCN).

## 🚀 Atividade Formativa IV – Testes de Software (Parte I)

Este projeto apresenta a implementação de uma lógica de carrinho de compras de um marketplace e a automatização de seus testes funcionais e estruturais utilizando Python e o framework nativo `unittest`.

### 🛠️ Tecnologias Utilizadas
* Python 3.x
* Framework `unittest` (nativo do Python)

### 📋 Cenários Testados
1. **Teste sem Desconto:** Valida se o carrinho calcula corretamente o valor total de itens abaixo de R$ 500,00.
2. **Teste com Desconto Automático:** Valida se a regra de negócio de 10% de desconto é aplicada corretamente para compras acima de R$ 500,00.

### 🔧 Como Executar os Testes

Para clonar o repositório e executar os testes na sua máquina local, execute os comandos abaixo no terminal:

```bash
# Clonar o repositório
git clone [https://github.com/seu-usuario/ads-qualidade-software-atividades.git](https://github.com/seu-usuario/ads-qualidade-software-atividades.git)

# Navegar até a pasta dos testes
cd ads-qualidade-software-atividades/atividade_iv_testes

# Executar os testes automatizados
python -m unittest test_carrinho.py
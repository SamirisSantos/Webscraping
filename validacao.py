# ============================================================
# Projeto: PL01
# Descrição: Webscraping
#
# Curso: Análise de Dados
# Módulo: Linguagens de scripting e linha de comandos
# Instituição: CEASE Digital
#
# Aluna:
#   - Samiris Santos
#
# validacao.py
# Arquivo de validação de inputs
#
# valida_num(num) | valida_intervalo() | valida_rating()
#
# ============================================================

def valida_num(msg):
	while True:
		try:
			valor = float(input(msg).replace(",", "."))
			if valor >= 0:
				return valor
			print("Inserir um valor positivo")
		except ValueError:
			print("Inserir um número válido")

def valida_intervalo():
	while True:
		preco1 = valida_num("Preço mínimo: ")
		preco2 = valida_num("Preço máximo: ")

		if preco1 <= preco2:
			return preco1, preco2
		
		print("O preço mínimo não pode ser maior que o máximo")

def valida_rating():
	while True:
		try:
			rating = int(input("Inserir o rating (1 a 5): "))
			if 1 <= rating <= 5:
				return rating
			print("Inserir um rating entre 1 e 5")
		except ValueError:
			print("Inserir um número inteiro válido")
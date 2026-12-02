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
# estatistica_livros.py
# Arquivo responsavel pela estatistica dos livros
#
# estatistica(lista)
#
# ============================================================

def estatistica(lista):
	total_livros = len(lista)

	# Dicionario inicial de rating
	ratings = {
		1: 0, 
		2: 0, 
		3: 0, 
		4: 0, 
		5: 0
		}
	# Dicionario inicial de preco
	precos = {
		"<= 10": 0,
		"> 10 e <= 25": 0,
		"> 25 e <= 50": 0,
		"> 50": 0,
		}
	
	for livro in lista:
		rating = livro["rating"]
		preco = livro["price"]
		# Contador de rating
		ratings[rating] += 1
		# Contador preço
		if preco <= 10:
			precos["<= 10"] += 1
		elif preco <= 25:
			precos["> 10 e <= 25"] += 1
		elif preco <= 50:
			precos["> 25 e <= 50"] += 1
		else:
			precos["> 50"] += 1
	
	return total_livros, ratings, precos


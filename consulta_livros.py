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
# consulta_livros.py
# Arquivo responsavel pela consultas dos livros
#
# busca_preco(lista, preco1, preco2) | busca_titulo_a(lista) 
# busca_rating(lista, rating)
#
# ============================================================

# Busca o livro pelo intervalo de preco
def busca_preco(lista, preco1, preco2):
	res = []
	for livro in lista:
		if preco1 <= livro["price"] <= preco2:
			res.append(livro)
	return res

# Busca o livro pelo que começa com A
def busca_titulo_a(lista):
	res = []
	for livro in lista:
		if livro["title"].upper().startswith("A"):
			res.append(livro)
	return res

# Busca o livro pelo rating
def busca_rating(lista, rating):
	res = []
	for livro in lista:
		if livro["rating"] == rating:
			res.append(livro)
	return res

#Busca o livro por titulo
def busca_titulo(lista, texto):
	res = []
	for livro in lista:
		if texto.upper() in livro["title"].upper():
			res.append(livro)
	return res

#Retorna ordenado por preco
def ordena_preco(lista, des=False):
	pares = []

	for livro in lista:
		pares.append((livro["price"], livro))
	
	pares.sort(key=lambda par: par[0], reverse = des)

	res = []
	for preco, livro in pares:
		res.append(livro)

	return res

#Ordena categoria
def ordena_categoria(lista, des=False):
	return sorted(lista, reverse=des)
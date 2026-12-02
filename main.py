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
# main.py
# Ficheiro principal do programa
#
# ============================================================

#importações
#importação de modulos
from validacao import *
from armazena_livros import *
from estatistica_livros import *
from consulta_livros import *

# importação de bibliotecas
import beaupy
import requests

# Mostra Livros
def mostra_livro(lista):
	if not lista:
		print("Livro não encontrado")
		return
	
	print(f"Total de Livros: {len(lista)}")
	
	for livro in lista:
		print()
		print(f"Título: {livro['title']}")
		print(f"Preço: £{livro['price']:.2f}")
		print(f"Ratong: {livro['rating']} estrelas")
		print(f"Capa: {livro['cover']}")

# Estatistica
def mostra_estatistica(listaLivro):
	total, rating, precos = estatistica(listaLivro)
	print()
	print("---------- Estatistica ----------")
	print(f"Total de livros: {total}")
	print("Total de rating: ")

	for rating, qnt in rating.items():
		print(f"{rating} estrelas: {qnt}")
	
	print("Total de livro por preço:")

	for intervalo, qnt in precos.items():
		print(f"{intervalo}: {qnt}")

# Mostrar categoria ordenada
def mostra_categoria(listaCategoria):
	ordenada = ordena_categoria(listaCategoria)
	for categoria in ordenada:
		print(f"- {categoria}")
	print(f"Total Categorias: {len(ordenada)}")

# Função que apresenta um menu interativo
def menu(listaLivro, listaCategorias):
	menu = [
		"1 - Listar livro por titulo começa com A", 
		"2 - Buscar livro por preço", 
		"3 - Buscar livro pro rating", 
		"4 - Consulta estatísticas dos livros", 
		"5 - Buscar livro por titulo",
		"6 - Listar livro por preço ordenado",
		"7 - Listar por categoria ordenado",
		"8 - Sair"
		]
	while True:
		print()
		print("MENU")
		indice = beaupy.select(
			menu, 
			cursor = ">", 
			cursor_style = "green",
			return_index = True)
		
		#Caso o usuário clique esc o programa fecha
		if indice is None:
			print("Saindo ...")
			break

		op = indice + 1

		match op:
			case 1:
				print("Mostrar Livros por Titulo iniciado por A")
				res = busca_titulo_a(listaLivro)
				mostra_livro(res)
			case 2:
				print("Buscar Livros por preço")
				preco1, preco2 = valida_intervalo()
				res = busca_preco(listaLivro, preco1, preco2)
				mostra_livro(res)
			case 3:
				print("Buscar Livros por rating")
				rating = valida_rating()
				res = busca_rating(listaLivro, rating)
				mostra_livro(res)
			case 4:
				mostra_estatistica(listaLivro)
			case 5:
				texto = input("Inserir um titulo: ")
				res = busca_titulo(listaLivro, texto)
				mostra_livro(res)
			case 6:
				res = ordena_preco(listaLivro)
				mostra_livro(res)
			case 7:
				mostra_categoria(listaCategorias)
			case 8:
				print("Saindo ...")
				break


def main():
	try:
		listaLivros, listaCategorias = preparar_dados()
	except requests.RequestException as erro:
		print(f"Não foi possível acessar o site: {erro}")
		return
	
	if len(listaLivros) != 1000:
		print("Não foi possivel carregar os 1000 livros")
		return
	print(f"Total de livros: {len(listaLivros)}")
	print(f"Total de categoria: {len(listaCategorias)}")

	menu(listaLivros, listaCategorias)

if __name__ == "__main__":
	main()

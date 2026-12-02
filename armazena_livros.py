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
# armazena_livros.py
# Arquivo responsavel pela informações do JSON
#
# load(filename) | save(lista, filename) | preprar_dados()
#
# ============================================================

#Importações
#importação de modulos
from scraping import *

# importação de bibliotecas
import json
import os

#Arquivo JSON
FILENAME = "json/books.json"
CATEGORIA_FILE = "json/categorias.json"

#Função carrega os livros em um arquivo JSON
def load(filename):
	try:
		with open(filename, "r", encoding="utf-8") as f:
			#Converte o JSON em um dicionario Python
			dados = json.load(f)
			#Verifica se o conteudo é uma lista
			if isinstance(dados,list):
				return dados
			else:
				print("Não foi possivel carregar o arquivo JSON")
				return []
	except FileNotFoundError:
		# Se nao existe, devolve uma lista vazia
		return []
	except json.JSONDecodeError:
		# Erro para arquivo JSON corrompido ou invalido
		print(f"Arquivo {filename}JSON não existe ou invalido")
		return []

# Função guardar os livros no ficheiro JSON
def save(lista, filename):
	try:
		pasta = os.path.dirname(filename)
		if pasta and not os.path.exists(pasta):
			os.makedirs(pasta)
		with open(filename, "w", encoding="utf-8") as f:
			# ensure_ascii=False
			# Permite guardar caracteres portugueses, 
			# como ç, ã e é, sem os converter em sequências Unicode.
			json.dump(lista, f, indent=4, ensure_ascii=False)
		print("Livro guardado com sucesso!")
	except Exception as erro:
		print(f"ERRO ao guardar os livros: {erro}")

def preparar_dados():
	listaLivros = load(FILENAME)
	listaCategoria = load(CATEGORIA_FILE)

	#Verifica se tem 1000 livros
	# Só faz o scraping se tiver menos de 1000 livros
	if len(listaLivros) == 1000 and len(listaCategoria) > 0:
		#print("Todos os livros guardados")
		#print("Livros carregados:", len(listaLivros))
		#print("Categorias carregadas:", len(listaCategoria))
		return listaLivros, listaCategoria

	#Extrair os dados de todos os livros (1000)
	livros, categorias = scraping()

	if len(livros) == 1000:
		save(livros, FILENAME)
		save(categorias, CATEGORIA_FILE)
		listaLivros = livros
		listaCategoria = categorias
	else:
		print(f"ERRO: Apenas {len(livros)} livros encontrados.")
	
	return listaLivros, listaCategoria

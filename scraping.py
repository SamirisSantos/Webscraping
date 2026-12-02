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
# scraping.py
# Arquivo
#
# ============================================================

# Importações
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import requests

#Endereço da pagina web que vai passar no Scraping
URL = "https://books.toscrape.com/index.html"

# Função extrai categorias
def extrair_cat(soup):
	categorias = []
	itens = soup.select(".side_categories ul ul li a")
	
	for item in itens:
		categoria = item.get_text(strip=True)
		categorias.append(categoria)
	
	return categorias

# Função extrai dados dos livros de uma pagina
def extrair_livros(soup, url_page):
	livros = []
	itens = soup.select("article.product_pod")

	# Dicionario do ratings correpondendo ao do site
	ratings = {
		"One": 1,
		"Two": 2,
		"Three": 3,
		"Four": 4,
		"Five": 5
	}

	for item in itens:
		# Buscar o titulo
		title = item.h3.a["title"]
		
		# Buscar o preco
		price = float(item.select_one(".price_color").text.replace("£", "").strip())

		#Buscar rating
		rating = ratings[item.select_one(".star-rating")["class"][1]]

		#Buscar capa
		cover = urljoin(url_page, item.select_one(".image_container img")["src"])
		livros.append({"cover": cover, "rating": rating, "title": title, "price": price})

	return livros

def scraping():
	livros = []
	categorias = []
	url_page = URL
	primeira_pagina = True

	while url_page:
		res = requests.get(url_page, timeout=30)
		res.raise_for_status()
		res.encoding = "utf-8"

		soup = BeautifulSoup(res.text, "html.parser")

		#Extrair as categorias na primeira pagina
		#Ajuda a ver se esta na primeira pagina
		# As categorias busca apenas nela, para evitar duplicidades
		if primeira_pagina:
			categorias = extrair_cat(soup)
			primeira_pagina = False

		livros.extend(extrair_livros(soup, url_page))

		# procura o botão "next"; se não existir, acabaram as páginas
		proximo = soup.select_one("li.next a")
		url_page = urljoin(url_page, proximo["href"]) if proximo else None
	return livros, categorias


# Books to Scrape

## Sobre o projeto

Este projeto foi desenvolvido no âmbito do módulo de **Linguagens de Scripting e Linha de Comandos**, integrado no curso de **Análise de Dados** da **CEASE Digital**.

O objetivo é desenvolver uma aplicação em Python que utiliza técnicas de **Web Scraping** para extrair informações do website [Books to Scrape](https://books.toscrape.com/), recolhendo dados de 1.000 livros e respetivas categorias.

A aplicação permite consultar os livros através de diferentes critérios e obter estatísticas sobre os dados recolhidos, utilizando ficheiros JSON para armazenar as informações e evitar a repetição do processo de extração.

## Funcionalidades

A aplicação permite:

- **Web Scraping:** extrair informações de 1.000 livros e respetivas categorias.
- **Armazenamento de dados:** guardar os livros e categorias em ficheiros JSON.
- **Carregamento de dados:** reutilizar os dados armazenados, evitando executar novamente o Web Scraping quando os ficheiros já estão completos.
- **Pesquisa por preço:** consultar livros dentro de um intervalo de preços definido pelo utilizador.
- **Pesquisa por título:** apresentar livros cujo título começa pela letra A.
- **Pesquisa por classificação:** consultar livros de acordo com o rating (1 a 5 estrelas).
- **Estatísticas:** apresentar o total de livros, a distribuição por classificação e os totais por intervalos de preço.
- **Categorias:** apresentar as categorias extraídas por ordem alfabética.
- **Validação de dados:** validar os valores introduzidos pelo utilizador.

## Tecnologias utilizadas

- Python
- Requests
- BeautifulSoup
- BeauPy
- JSON

## Estrutura do projeto

```text
PL_01_SamirisSantos/
│
├── main.py                  # Menu principal da aplicação
├── README.md                # Documentação do projeto
│
├── json/
│   ├── books.json           # Dados dos livros extraídos
│   └── categorias.json      # Categorias extraídas
│
├── scraping.py              # Extração de livros e categorias
├── armazenamento.py         # Carregamento e armazenamento dos dados
├── consultas.py             # Funções de pesquisa de livros
├── estatisticas.py          # Cálculo das estatísticas
└── validacao.py             # Validação dos dados de entrada
```

## Armazenamento de dados

A aplicação utiliza ficheiros JSON para armazenar os dados extraídos do website:

- `books.json`: guarda as informações dos 1.000 livros, incluindo capa, título, preço e classificação.
- `categorias.json`: guarda a lista de categorias disponíveis no website.

Na primeira execução, caso os ficheiros não existam ou não contenham os dados necessários, a aplicação realiza o Web Scraping e guarda os resultados.

Nas execuções seguintes, os dados são carregados diretamente dos ficheiros JSON, evitando uma nova extração.

## Execução da aplicação

Para executar a aplicação, basta correr o ficheiro principal a partir da pasta do projeto:

```bash
python3 main.py
```

---

## 👩‍💻

**Samiris Santos** — [LinkedIn](https://www.linkedin.com/in/samiris-santos/)

*Linguagens de Scripting e Linha de Comandos | Análise de Dados | CEASE Digital*
"""
scraper_concorrente.py
Exemplo simples de web scraper para coletar produtos e preços de uma busca pública.
ATENÇÃO: Use com responsabilidade e respeite robots.txt e termos do site alvo.
"""
import requests
from bs4 import BeautifulSoup
import pandas as pd

def coletar_mercadolivre(busca="tenis-nike", paginas=1):
    produtos = []
    for p in range(1, paginas+1):
        url = f"https://lista.mercadolivre.com.br/{busca}_Desde_{(p-1)*48+1}"
        print("Buscando:", url)
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        itens = soup.select(".ui-search-result__content")
        for item in itens:
            nome_tag = item.select_one(".ui-search-item__title")
            preco_tag = item.select_one(".andes-money-amount__fraction")
            if nome_tag and preco_tag:
                nome = nome_tag.get_text(strip=True)
                preco_raw = preco_tag.get_text(strip=True).replace(".","").replace(",","").strip()
                try:
                    preco = float(preco_raw)
                except:
                    preco = None
                produtos.append({"Produto": nome, "Preço": preco})
    return pd.DataFrame(produtos)

if __name__ == "__main__":
    df = coletar_mercadolivre("tenis-nike", paginas=1)
    df.to_excel("concorrentes.xlsx", index=False)
    print("Dados de concorrentes salvos em concorrentes.xlsx")

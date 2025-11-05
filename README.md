# 🧢 Monitor NV Imports

Projeto em Python para monitorar vendas, faturamento e lucro da NV Imports.
Inclui um dashboard simples (Streamlit), um exemplo de web scraper opcional, e uma planilha de exemplo.

## Arquivos
- `dashboard_nv.py` - Aplicação Streamlit (dashboard interativo).
- `scraper_concorrente.py` - Exemplo opcional de web scraper (coleta preços de busca pública).
- `dados_vendas.xlsx` - Planilha de exemplo com colunas: Produto, Categoria, Preço, Custo, Vendas, Mês.
- `requirements.txt` - Dependências Python.
- `README.md` - Este arquivo.

## Como usar (Windows)
1. Crie e ative um ambiente virtual (opcional, mas recomendado):
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Atualize `dados_vendas.xlsx` com seus próprios dados (mantenha as colunas: Produto, Categoria, Preço, Custo, Vendas, Mês).

4. Rodar o dashboard localmente:
   ```bash
   streamlit run dashboard_nv.py
   ```

5. (Opcional) Rodar o scraper de concorrentes:
   ```bash
   python scraper_concorrente.py
   ```
   > ATENÇÃO: Respeite `robots.txt` e termos de uso dos sites. Use scraping com responsabilidade.

## Deploy mínimo (Streamlit Cloud)
1. Crie um repositório no GitHub com esses arquivos.
2. Acesse https://streamlit.io/cloud e conecte ao repositório.
3. Escolha `dashboard_nv.py` como arquivo de entrada e clique em Deploy.

## Observações
- O dashboard já calcula: faturamento (Preço × Vendas), custo total (Custo × Vendas) e lucro (Faturamento − CustoTotal).
- Margens são mostradas em porcentagem.

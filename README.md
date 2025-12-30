# 🕵️‍♂️ Rastreador de Preços (Python + SQL)

Bot desenvolvido em Python que monitora preços de produtos no Mercado Livre e salva o histórico automaticamente em um banco de dados SQLite.

## 🚀 Tecnologias Utilizadas
* **Python** (Linguagem Principal)
* **BeautifulSoup** (Web Scraping / Extração de dados)
* **SQLite** (Banco de Dados SQL local)
* **Git/GitHub** (Versionamento de código)

## ⚙️ Funcionalidades
1.  **Acessa** o site do Mercado Livre simulando um navegador real.
2.  **Identifica** produtos (Nome, Preço e Link) mesmo com mudanças de layout.
3.  **Limpa** os dados (remove R$, vírgulas, etc).
4.  **Salva** tudo em um arquivo `precos.db` para análise futura.

## 🛠️ Como Rodar este Projeto
1.  Clone o repositório.
2.  Crie o ambiente virtual: 
    ```bash
    python -m venv venv
    ```
3.  Ative o ambiente e instale as bibliotecas:
    ```bash
    pip install requests beautifulsoup4
    ```
4.  Execute o robô:
    ```bash
    python app.py
    ```

---
*Desenvolvido para fins de estudo em Automação e Dados.*
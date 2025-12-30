import requests
from bs4 import BeautifulSoup
import sqlite3  # <--- Biblioteca nativa de Banco de Dados
from datetime import datetime

# --- CONFIGURAÇÕES ---
url = "https://lista.mercadolivre.com.br/pneu-continental-nissan-kicks"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def criar_banco():
    """Cria o banco de dados e a tabela se eles não existirem"""
    conn = sqlite3.connect('precos.db') # Cria o arquivo
    cursor = conn.cursor()
    
    # Comando SQL puro para criar tabela
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            preco REAL,
            link TEXT,
            data_coleta TEXT
        )
    ''')
    conn.commit()
    conn.close()

def salvar_no_banco(nome, preco, link):
    """Insere um produto no banco"""
    conn = sqlite3.connect('precos.db')
    cursor = conn.cursor()
    data_hoje = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Comando SQL INSERT
    cursor.execute('''
        INSERT INTO historico (nome, preco, link, data_coleta)
        VALUES (?, ?, ?, ?)
    ''', (nome, preco, link, data_hoje))
    
    conn.commit()
    conn.close()

def limpar_preco(texto_preco):
    if not texto_preco: return 0.0
    apenas_numeros = texto_preco.replace("R$", "").replace(".", "").replace(",", ".").strip()
    try: return float(apenas_numeros)
    except: return 0.0

# --- EXECUÇÃO ---
print("💾 Configurando banco de dados...")
criar_banco()

print(f"🕵️‍♂️ Iniciando rastreamento...")

try:
    response = requests.get(url, headers=headers)
    site = BeautifulSoup(response.text, 'html.parser')

    # Busca Cards (Estratégia Híbrida)
    cards = site.find_all('div', class_='ui-search-result__wrapper')
    if not cards:
        cards = site.find_all('div', class_='poly-card')
    
    print(f"📦 Encontrei {len(cards)} produtos. Salvando no banco...")

    contagem_salva = 0
    for card in cards[:10]: # Aumentei para salvar 10 produtos
        
        # 1. Título
        titulo_tag = card.find('h2') 
        if not titulo_tag:
            # Tenta pegar de dentro do link se não achar h2
            link_tag = card.find('a')
            titulo = link_tag.get_text().strip() if link_tag else "Sem Título"
        else:
            titulo = titulo_tag.get_text().strip()

        # 2. Preço
        preco_tag = card.find('span', class_='andes-money-amount__fraction')
        preco_texto = preco_tag.get_text() if preco_tag else "0"
        preco_final = limpar_preco(preco_texto)

        # 3. Link
        link_tag = card.find('a')
        link = link_tag['href'] if link_tag else ""

        # SÓ SALVA SE TIVER PREÇO REAL
        if preco_final > 0:
            salvar_no_banco(titulo, preco_final, link)
            print(f"✅ Salvo: {titulo[:30]}... | R$ {preco_final}")
            contagem_salva += 1

    print("-" * 50)
    print(f"🏁 Finalizado! {contagem_salva} novos preços salvos no arquivo 'precos.db'.")

except Exception as e:
    print(f"💥 Erro: {e}")
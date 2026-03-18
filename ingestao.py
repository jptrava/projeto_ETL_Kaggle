import pandas as pd
from sqlalchemy import create_engine
import os

# 1. Configurar a conexão com o PostgreSQL do Docker
engine = create_engine('postgresql://admin:password123@localhost:5432/dw_portfolio')

# 2. O CAMINHO EXATO QUE DESCOBRIMOS 
# (Usando o 'r' antes das aspas para o Windows entender as barras invertidas)
pasta_dados = r"C:\Users\João Santos\Documents\Estudos dados\archive"

# 3. Lista dos arquivos mais importantes para o nosso Data Warehouse
arquivos_para_carregar = [
    'olist_customers_dataset.csv',
    'olist_orders_dataset.csv',
    'olist_order_items_dataset.csv',
    'olist_products_dataset.csv'
]

print("Iniciando o pipeline de ingestão local...\n")

# 4. Loop para ler cada CSV e jogar no banco
for arquivo in arquivos_para_carregar:
    caminho_completo = os.path.join(pasta_dados, arquivo)
    
    # Limpa o nome da tabela (ex: olist_orders_dataset.csv vira apenas orders_dataset)
    nome_tabela = arquivo.replace('.csv', '').replace('olist_', '')
    
    print(f"Lendo o arquivo: {arquivo}...")
    
    # Lendo o CSV
    df = pd.read_csv(caminho_completo)
    
    # Padroniza nomes de colunas por segurança
    df.columns = [str(c).lower().replace(' ', '_') for c in df.columns]
    
    print(f"Enviando {len(df)} linhas para a tabela '{nome_tabela}' no Postgres...")
    df.to_sql(nome_tabela, engine, if_exists='replace', index=False)
    print("-" * 40)

print("\nSucesso! Carga do Dia 1 concluída. Parabéns!")
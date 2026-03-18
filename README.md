# 🛒 E-commerce Data Pipeline (Olist) - End-to-End ELT

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED?logo=docker&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?logo=postgresql&logoColor=white)
![dbt](https://img.shields.io/badge/dbt-Data_Build_Tool-FF694B?logo=dbt&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)

## 📌 Sobre o Projeto
Este projeto é um pipeline de Engenharia de Dados ponta a ponta (End-to-End) focado na extração, transformação e visualização de dados do e-commerce brasileiro **Olist** (dataset público do Kaggle). 

O objetivo principal foi construir uma arquitetura moderna baseada no paradigma **ELT (Extract, Load, Transform)**, onde os dados brutos são carregados em um Data Warehouse local e as regras de negócio e modelagens dimensionais são executadas pelo motor do banco de dados utilizando o **dbt**.

O projeto foi desenvolvido como parte de um portfólio prático, aplicando conceitos sólidos de Análise e Desenvolvimento de Sistemas e Engenharia de Dados.

## 🏗️ Arquitetura e Tecnologias

O fluxo de dados foi desenhado da seguinte forma:

1. **Extração e Carga (Python + Pandas):** Leitura dos arquivos `.csv` do Kaggle e inserção massiva dos dados brutos na **Camada Bronze** do banco de dados.
2. **Armazenamento (Docker + PostgreSQL):** Um container Docker rodando PostgreSQL atua como nosso Data Warehouse (`dw_portfolio`).
3. **Transformação e Modelagem (dbt):** Utilização do dbt-core para limpar, cruzar e modelar os dados em um **Schema Estrela (Star Schema)**:
   - **Camada Prata (Dimensões):** `dim_clientes`, `dim_produtos`.
   - **Camada Ouro (Fato):** `fato_vendas` (cruzamento de pedidos, itens e cálculo de ticket total).
4. **Visualização (Streamlit):** Uma aplicação web em Python que consome a Camada Ouro em tempo real para exibir KPIs e gráficos gerenciais.

## 📂 Estrutura do Banco de Dados (Star Schema)
* **`analytics.dim_clientes`**: Dados limpos e traduzidos de localização dos clientes (CEP, Cidade, Estado).
* **`analytics.dim_produtos`**: Cadastro de produtos e suas dimensões físicas e categorias.
* **`analytics.fato_vendas`**: Tabela central contendo as transações, status do pedido, valor do produto, valor do frete e o total consolidado (`valor_total`).

---

## 🚀 Como Executar o Projeto na Sua Máquina

### Pré-requisitos
Antes de começar, você precisará ter instalado em sua máquina:
* [Git](https://git-scm.com/)
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Aberto e rodando em segundo plano)
* [Python 3.12+](https://www.python.org/downloads/)

### Passo a Passo

**1. Clone o repositório**

    git clone https://github.com/SEU_USUARIO/projeto_ETL_Kaggle.git
    cd projeto_ETL_Kaggle

**2. Suba a infraestrutura do Banco de Dados**
Utilize o Docker Compose para criar e iniciar o container do PostgreSQL:

    docker-compose up -d

*(O banco estará disponível na porta 5432 com usuário admin e senha password123)*

**3. Crie e ative o Ambiente Virtual Python (venv)**
Para evitar conflitos de dependências, crie um ambiente isolado:

    # No Windows
    py -3.12 -m venv venv
    .\venv\Scripts\activate

    # No Linux/Mac
    python3 -m venv venv
    source venv/bin/activate

**4. Instale as dependências**

    pip install pandas sqlalchemy psycopg2-binary dbt-core dbt-postgres streamlit

**5. Execute a Transformação dos Dados (dbt)**
Entre na pasta do dbt e rode as transformações para criar as tabelas no esquema `analytics`:

    cd transformacoes_olist
    dbt run

**6. Inicie o Dashboard Web (Streamlit)**
Volte para a pasta raiz do projeto e inicie a aplicação visual:

    cd ..
    streamlit run dashboard.py

*O dashboard será aberto automaticamente no seu navegador padrão no endereço http://localhost:8501.*

---

## 🛑 Como Encerrar o Ambiente
Para não consumir memória do seu computador após o uso, encerre os serviços:

1. No terminal onde o Streamlit está rodando, pressione `Ctrl + C`.
2. Desative o ambiente virtual:

    deactivate

3. Desligue o container do Docker:

    docker-compose stop

---

## 👨‍💻 Autor
**João Santos**
*Estudante de Análise e Desenvolvimento de Sistemas | Foco em Engenharia de Dados e Backend*
[LinkedIn](https://linkedin.com/in/joaopedrodesantos) | [GitHub](https://github.com/jptrava)
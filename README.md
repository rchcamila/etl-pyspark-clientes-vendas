# **Desafio Técnico — ETL com PySpark**

Este projeto implementa um pipeline de ETL (Extract, Transform, Load) utilizando PySpark, com o objetivo de integrar dados de clientes e vendas a partir de diferentes formatos de entrada, realizar transformações e gerar saídas estruturadas para análise. O pipeline foi desenvolvido para execução local, com foco em clareza, organização do código e boas práticas para desafios técnicos.

## Estrutura do Projeto    

ETL-PYSPARK-CLIENTES-VENDAS/  
│
├── src/  
│   └── etl.py  
│  
├── data/  
│   ├── clientes.csv  
│   └── vendas.txt  
│
├── tests/  
│   └── test_etl.py  
│  
├── README.md  
├── questionario.md  
├── requirements.txt  
    

## Dados de Entrada  
### clientes.csv

Arquivo CSV separado por ponto e vírgula (;), contendo os dados cadastrais dos clientes.

**Exemplo:**

    cliente_id;nome;data_nascimento

    1;Ana Lima;15/01/1990

    2;Carlos Silva;20/05/1985


Observação: o arquivo utiliza encoding ISO-8859-1 (Latin-1) para suportar corretamente caracteres acentuados.

### vendas.txt

Arquivo texto de formato posicional fixo, onde cada campo ocupa um intervalo específico de caracteres.

    Campo	  |   Posições  
    venda_id	  1–5  
    cliente_id	  6–10  
    produto_id	  11–15  
    valor	      16–20  
    data_venda	  21–28  

O campo "valor" possui duas casas decimais implícitas  
O campo data_venda está no formato YYYYMMDD

Exemplo:  
00001 10001 00001 12345 20230401


## Funcionamento do Pipeline  
**Extract**

* Leitura do clientes.csv com definição explícita de separador, encoding e conversão de tipos
* Leitura manual do vendas.txt, realizando o parse dos campos com base em suas posições

**Transform**

* Conversão de tipos (inteiros, valores monetários e datas)
* Join entre vendas e clientes usando cliente_id
* Cálculo das métricas:
* Quantidade de vendas
* Valor total de vendas
* Ticket médio

**Load**  
Geração de dois arquivos de saída no formato CSV:

* Resumo por cliente
* Balanço por produto

A pasta output é criada automaticamente durante a execução.

## Arquivos de Saída

 **resumo_clientes.csv**   
Resumo das vendas por cliente.

    Colunas:

    cliente_id  
    nome  
    quantidade_vendas  
    total_vendas  
    ticket_medio  

**balanco_produtos.csv**  
Resumo das vendas por produto.

    Colunas:    
     
    produto_id  
    quantidade_vendas_produto  
    total_vendas_produto  
    ticket_medio_produto  

## Como Executar o Projeto  

### 1. Instalar dependências

**pip install -r requirements.txt**

### 2. Executar o pipeline

Na pasta do projeto: **python etl.py --clientes clientes.csv --vendas vendas.txt**


Opcionalmente, é possível definir a pasta de saída:
 **python etl.py --clientes clientes.csv --vendas vendas.txt --outdir output**

## Testes Automatizados

O projeto conta com testes automatizados utilizando pytest, que validam:

* O schema gerado na leitura do arquivo vendas.txt
* A geração correta do resumo por cliente
* A regra de negócio do cálculo do ticket médio

Executar os testes: **pytest -q**


Observação: podem aparecer warnings relacionados a dependências internas do Spark/Jupyter, que não afetam o funcionamento do projeto.

## Tecnologias Utilizadas

* Python
* PySpark
* Pandas
* Pytest

## Observações Finais

O uso de toPandas() para escrita dos arquivos CSV foi adotado para facilitar a execução em ambiente Windows, evitando dependências adicionais do Hadoop.

Em cenários de grande volume de dados, recomenda-se utilizar a escrita nativa do Spark (CSV ou Parquet).

O projeto foi desenvolvido com foco em clareza, organização e facilidade de manutenção.

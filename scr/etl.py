from pyspark.sql import SparkSession #importar a Spark Session
from pyspark.sql.functions import to_date, col, substring #importar funções necessárias
from pyspark.sql.functions import sum as spark_sum,count as spark_count  #importar funções de agregação com alias
from pyspark.sql.functions import round as spark_round

def create_spark(app_name: str = "etl_clientes") -> SparkSession: #função para criar a Spark Session
    return SparkSession.builder.appName(app_name).getOrCreate() #retornar a Spark Session criada


def read_clientes(spark, path: str):
    # Identificação dos tipos de dados das colunas
    df_clientes = (spark.read
        .option("header", True)
        .option("delimiter", ";")
        .option("inferSchema", True)
        .option("encoding", "ISO-8859-1")
        .csv(path)
    )

    # converter a coluna de data_nascimento (string) para tipo date
    df_clientes = df_clientes.withColumn(
        "data_nascimento",
        to_date("data_nascimento", "dd/MM/yyyy")
    )

    return df_clientes


def read_vendas(spark, path: str):

    #ler o arquivo de vendas
    df_vendas_raw = spark.read.text(path)

        #extrair as colunas do arquivo de vendas
    df_vendas = df_vendas_raw.select(             #raw representa o dado exatamente como chegou.
        substring(col("value"), 1, 5).alias("venda_id"),
        substring(col("value"), 6, 5).alias("cliente_id"),
        substring(col("value"), 11, 5).alias("produto_id"),
        substring(col("value"), 16, 8).alias("valor_venda"),
        substring(col("value"), 24, 8).alias("data_venda")
        #substring(coluna, posição_inicial, tamanho/quantidade de caracteres)
    )

     #conversão dos tipos de dados das colunas
    df_vendas = (df_vendas
        .withColumn("venda_id", col("venda_id").cast("int"))
        .withColumn("cliente_id", col("cliente_id").cast("int")) 
        .withColumn("produto_id", col("produto_id").cast("int")) 
        .withColumn("valor_venda", (col("valor_venda").cast("double")/100)) 
        .withColumn("data_venda", to_date(col("data_venda"), "yyyyMMdd"))
    )
    return df_vendas



def build_resumo_clientes(df_clientes, df_vendas):

#realizar o join entre as duas dataframes, vendas e clientes através do id do cliente
    df_vendas_com_cliente = df_vendas.join(df_clientes, on = "cliente_id", how = "inner") #inner traz apenas os registros que possuem correspondência em ambas as tabelas


    #criar o resumo de compras por cliente
    resumo_clientes = df_vendas_com_cliente.groupBy("cliente_id", "nome").agg(
        spark_count("*").alias("quantidade_vendas"),
        spark_sum("valor_venda").alias("total_vendas")
    )

    resumo_clientes = resumo_clientes.withColumn(
        "ticket_medio",
        spark_round(col("total_vendas") / col("quantidade_vendas"), 2)
    ).orderBy("total_vendas", ascending=False)

    return resumo_clientes


def build_balanco_produtos(df_vendas):

    #criar o balanço de vendas por produto
    balanco_produtos = df_vendas.groupBy("produto_id").agg(
        spark_count("*").alias("quantidade_vendas_produto"),
        spark_sum("valor_venda").alias("total_vendas_produto")
    )

    balanco_produtos = balanco_produtos.withColumn(
        "ticket_medio_produto",
        spark_round(col("total_vendas_produto") / col("quantidade_vendas_produto"), 2)
    ).orderBy("total_vendas_produto", ascending=False)

    return balanco_produtos





import os
def write_outputs(resumo_clientes, balanco_produtos, outdir: str): 
    os.makedirs(outdir, exist_ok=True)

    
    resumo_path = os.path.join(outdir, "resumo_clientes.csv")
    balanco_path = os.path.join(outdir, "balanco_produtos.csv")

    # Usando pandas para evitar o problema do Hadoop/HADOOP_HOME no Windows

    resumo_clientes.toPandas().to_csv(resumo_path, index=False, sep=";",  encoding="utf-8-sig")
    balanco_produtos.toPandas().to_csv(balanco_path, index=False, sep=";", encoding="utf-8-sig")

    print(f"Arquivos gerados em: {outdir}")
    print(f"- {resumo_path}")
    print(f"- {balanco_path}")




import argparse
def parse_args():
    parser = argparse.ArgumentParser(description="ETL com PySpark - clientes e vendas")
    parser.add_argument("--clientes", required=True, help="Caminho do arquivo clientes.csv")
    parser.add_argument("--vendas", required=True, help="Caminho do arquivo vendas.txt")
    parser.add_argument("--outdir", default="output", help="Pasta de saída (default: output)")
    return parser.parse_args()


def validate_columns(df, required_columns: list, df_name: str): #função para validar colunas obrigatórias
    missing = [c for c in required_columns if c not in df.columns] 
    if missing:
        raise ValueError(
            f"DataFrame '{df_name}' está faltando colunas obrigatórias: {missing}"
        )



def main():
    args = parse_args()

    # validação dos arquivos de entrada
    if not os.path.isfile(args.clientes):
        raise FileNotFoundError(f"Arquivo de clientes não encontrado: {args.clientes}")

    if not os.path.isfile(args.vendas):
        raise FileNotFoundError(f"Arquivo de vendas não encontrado: {args.vendas}")


    spark = create_spark("etl_clientes")

    df_clientes = read_clientes(spark, args.clientes)
    df_vendas = read_vendas(spark, args.vendas)


    # validação de schema
    validate_columns(
        df_clientes,
        ["cliente_id", "nome", "data_nascimento"],
        "clientes"
    )

    validate_columns(
        df_vendas,
        ["venda_id", "cliente_id", "produto_id", "valor_venda", "data_venda"],
        "vendas"
    )

    resumo_clientes = build_resumo_clientes(df_clientes, df_vendas)
    balanco_produtos = build_balanco_produtos(df_vendas)

   
    #resumo_clientes.show(truncate=False)
    #balanco_produtos.show(truncate=False)

    write_outputs(resumo_clientes, balanco_produtos, args.outdir)

    spark.stop()




if __name__ == "__main__":
    main()




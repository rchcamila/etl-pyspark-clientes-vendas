import os
import sys

# adiciona a pasta raiz do projeto (onde está o etl.py) no path do Python
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from etl import create_spark, read_vendas, read_clientes, build_resumo_clientes


def test_read_vendas_schema():
    spark = create_spark("test")

    df = read_vendas(spark, "vendas.txt")

    expected_columns = {
        "venda_id",
        "cliente_id",
        "produto_id",
        "valor_venda",
        "data_venda",
    }

    assert set(df.columns) == expected_columns
    spark.stop()


def test_resumo_clientes_columns_and_not_empty():
    spark = create_spark("test")

    df_clientes = read_clientes(spark, "clientes.csv")
    df_vendas = read_vendas(spark, "vendas.txt")

    resumo = build_resumo_clientes(df_clientes, df_vendas)

    expected_cols = {
        "cliente_id",
        "nome",
        "quantidade_vendas",
        "total_vendas",
        "ticket_medio",
    }
    assert expected_cols.issubset(set(resumo.columns))
    assert resumo.count() > 0

    spark.stop()


def test_ticket_medio_equals_total_div_qtd():
    spark = create_spark("test")

    df_clientes = read_clientes(spark, "clientes.csv")
    df_vendas = read_vendas(spark, "vendas.txt")

    resumo = build_resumo_clientes(df_clientes, df_vendas)

    row = (
        resumo.select("total_vendas", "quantidade_vendas", "ticket_medio")
        .limit(1)
        .collect()[0]
    )

    total = float(row["total_vendas"])
    qtd = int(row["quantidade_vendas"])
    ticket = float(row["ticket_medio"])

    expected = round(total / qtd, 2)
    assert ticket == expected

    spark.stop()

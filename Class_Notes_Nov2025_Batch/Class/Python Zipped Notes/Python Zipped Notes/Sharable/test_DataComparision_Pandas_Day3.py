import pandas as pd
from sqlalchemy import create_engine
import cx_Oracle
import oracledb

mysql_engine_src = create_engine("mysql+pymysql://root:Admin%40143@localhost:3308/nov25_db")

oracle_engine_tgt = create_engine("oracle+cx_oracle://system:admin@localhost:1521/xe")

query_mysql_src1 = "select * from customer_processed where CustomerID !='C001'"
query_mysql_src = "select * from customer_processed"
query_oracle_tgt = "select * from customer_info"


def test_compareData1():
    df_src = pd.read_sql(query_mysql_src, mysql_engine_src)
    df_tgt = pd.read_sql(query_oracle_tgt, oracle_engine_tgt)
    assert df_src.equals(df_tgt), "data between source and target doesn not match"


def test_compareData2():
    df_src = pd.read_sql(query_mysql_src1, mysql_engine_src)
    df_tgt = pd.read_sql(query_oracle_tgt, oracle_engine_tgt)
    assert df_src.equals(df_tgt), "data between source and target doesn not match"





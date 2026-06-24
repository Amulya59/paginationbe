import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("products_dataset.csv")

engine = create_engine(
    "mysql+pymysql://root:OfSytjVVigoecXVBpQLedXtBQDKfLxIE@reseau.proxy.rlwy.net:47989/railway"
)

df.to_sql(
    "products",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=5000
)

print("Data inserted successfully!")
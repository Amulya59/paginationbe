from sqlalchemy import create_engine, text

DATABASE_URL = "mysql+pymysql://root:OfSytjVVigoecXVBpQLedXtBQDKfLxIE@reseau.proxy.rlwy.net:47989/products"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:
    result = conn.execute(text("SELECT COUNT(*) FROM products"))
    print(result.fetchone())
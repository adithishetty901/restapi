from sqlalchemy import create_engine, text

DATABASE_URL = "mysql+pymysql://root:Adit%401234@localhost:3306/jaya"

engine = create_engine(DATABASE_URL, echo=True)

try:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
        print("Database connection successful")
except Exception as e:
    print("Database connection failed:", e)

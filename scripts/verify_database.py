from sqlalchemy import text

from app.database import engine
from app.config import DB_NAME

print("Testing Enterprise 360 database connection...")

try:
    with engine.connect() as connection:
        database = connection.execute(
            text("SELECT DATABASE()")
        ).scalar()

        tables = connection.execute(
            text("SHOW TABLES")
        ).all()

        print("Connection successful!")
        print("Database:", database)
        print("Tables:")

        for table in tables:
            print("-", table[0])

except Exception as error:
    print("Database connection failed!")
    print(error)

finally:
    engine.dispose()



from sqlalchemy import text
from database import engine

def main():
    with engine.connect() as connection:
        database_name = connection.execute(text("SELECT current_database();")).scalar()
        print(f"Connected to database: {database_name}")

if __name__ == "__main__":
    main()
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

password = os.getenv("POSTGRES_PASSWORD")

if not password:
    raise RuntimeError("POSTGRES_PASSWORD is missing from your root .env")

database_url = URL.create(
    drivername="postgresql+psycopg",
    username="wardrobe",
    password=password,
    host="127.0.0.1",
    port=5432,
    database="wardrobe",
)

engine = create_engine(
    database_url,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 5},
)
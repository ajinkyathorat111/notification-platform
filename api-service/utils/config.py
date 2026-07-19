from dotenv import load_dotenv
import os


load_dotenv()

DB_HOST=os.getenv("DB_HOST", "localhost")
DB_PORT=os.getenv("DB_PORT", 5432)
DB_NAME=os.getenv("DB_NAME", "postgres")
DB_USER=os.getenv("DB_USER", "postgres")
DB_PASSWORD=os.getenv("DB_PASSWORD", "postgres")

BROKER_HOST=os.getenv("BROKER_HOST", "127.0.0.1")
BROKER_PORT=os.getenv("BROKER_PORT",5672)
BROKER_USER=os.getenv("BROKER_USER", "")
BROKER_PASSWORD=os.getenv("BROKER_PASSWORD", "")

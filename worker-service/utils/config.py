from dotenv import load_dotenv
import os


load_dotenv()

DB_HOST=os.getenv("DB_HOST", "localhost")
DB_PORT=os.getenv("DB_PORT", 5432)
DB_NAME=os.getenv("DB_NAME", "postgres")
DB_USER=os.getenv("DB_USER", "postgres")
DB_PASSWORD=os.getenv("DB_PASSWORD", "postgres")

BROKER_URL=os.getenv("BROKER_URL", "pyamqp://127.0.0.1:5672//")
import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "kgdb")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")
GRAPH_NAME = "knowledge_graph"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# Groq model configuration
GROQ_MODEL = "llama-3.1-8b-instant"

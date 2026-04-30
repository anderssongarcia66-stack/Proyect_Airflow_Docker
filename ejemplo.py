from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env")  # carga el archivo .env

print(os.getenv("API_KEY"))

import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

host = os.getenv("MONGO_HOST", "localhost")
port = int(os.getenv("MONGO_PORT", 27017))
usuario = os.getenv("MONGO_USER", "")
senha = os.getenv("MONGO_PASS", "")
banco_nome = os.getenv("MONGO_DB", usuario)

cliente_mongo = MongoClient(
    host=host,
    port=port,
    username=usuario,
    password=senha,
    authSource=banco_nome,
    authMechanism="SCRAM-SHA-1"
)

banco = cliente_mongo[banco_nome]
produtos = banco["produtos"]

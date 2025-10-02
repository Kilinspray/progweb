# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. String de conexão com o banco. Substitua com suas credenciais. [cite: 226]
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:Pedro%400520@localhost/prog_web3"

# 2. A "engine" é o ponto de entrada para o banco de dados. [cite: 228]
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Cada instância de SessionLocal será uma sessão (uma "conversa") com o banco. [cite: 230, 231]
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Usaremos esta Base para que todos os nossos modelos de tabela do SQLAlchemy herdem dela. [cite: 232]
Base = declarative_base()

# 5. Função de Injeção de Dependência: garante que a sessão com o banco seja sempre
#    criada para uma requisição e fechada ao final dela. [cite: 234]
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
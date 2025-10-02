# security.py
from passlib.context import CryptContext

# Usa o algoritmo argon2 para a criptografia
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# Função para verificar se uma senha em texto puro corresponde a uma senha criptografada
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# Função para gerar a versão criptografada (hash) de uma senha
def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)
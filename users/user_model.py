# users/user_model.py

from sqlalchemy import Column, Integer, String
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from database import Base # Importamos a Base que acabamos de criar

# ==================================
# MODELO DA TABELA (SQLAlchemy)
# ==================================
# O PORQUÊ: Esta classe define a estrutura da tabela 'users' no banco de dados. [cite: 237]
# O SQLAlchemy a usará para criar a tabela e para fazer consultas.
class User(Base):
    __tablename__ = "users"  # Nome da tabela no banco. [cite: 238]

    # O PORQUÊ: Colunas da tabela com seus tipos e regras.
    id = Column(Integer, primary_key=True, index=True) # Chave primária, auto-incrementada.
    email = Column(String, unique=True, index=True) # E-mail deve ser único para evitar cadastros duplicados. [cite: 238]
    hashed_password = Column(String) # Armazenaremos a senha criptografada, nunca em texto puro. [cite: 238]

# ==================================
# SCHEMAS (Pydantic) - O "CONTRATO" DA API
# ==================================
# O PORQUÊ: Estas classes definem como os dados são validados e formatados ao entrar
# ou sair da nossa API. [cite: 238]

# O PORQUÊ: Schema para os dados que o cliente envia ao CRIAR um usuário. [cite: 239]
class UserCreate(BaseModel):
    # O PORQUÊ: EmailStr garante que o texto recebido tenha um formato de e-mail válido. [cite: 179]
    email: EmailStr
    # O PORQUÊ: Field(min_length=8) cria uma regra de negócio: a senha deve ter no mínimo 8 caracteres. [cite: 181]
    password: str = Field(min_length=8)

# O PORQUÊ: Schema para os dados que a API RETORNA ao cliente. Note que NUNCA
# incluímos a senha aqui por segurança. [cite: 184, 243]
class UserPublic(BaseModel):
    id: int
    email: EmailStr
    
    # O PORQUÊ: Permite que este schema Pydantic seja criado a partir de um objeto SQLAlchemy. [cite: 244]
    model_config = ConfigDict(from_attributes=True)
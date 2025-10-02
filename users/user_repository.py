# users/user_repository.py

from sqlalchemy.orm import Session
from . import user_model # Importa os modelos que acabamos de criar
from security import get_password_hash # Importa nossa função de criptografia

# O PORQUÊ: Uma função para buscar um único usuário pelo e-mail.
# Ela recebe a sessão do banco (db) e o e-mail a ser buscado.
def get_user_by_email(db: Session, email: str):
    # O PORQUÊ: db.query(user_model.User) - Inicia uma consulta na tabela User.
    # .filter(user_model.User.email == email) - Filtra pelo e-mail fornecido.
    # .first() - Retorna o primeiro resultado ou None se não encontrar nada. [cite: 252]
    return db.query(user_model.User).filter(user_model.User.email == email).first()

# O PORQUÊ: Uma função para criar um novo usuário no banco.
# Recebe a sessão do banco (db) e os dados validados do usuário (user).
def create_user(db: Session, user: user_model.UserCreate):
    # O PORQUÊ: Criptografamos a senha ANTES de salvá-la no banco. [cite: 254]
    hashed_password = get_password_hash(user.password)
    # O PORQUÊ: Criamos uma instância do modelo da TABELA (SQLAlchemy)
    # com os dados recebidos do schema Pydantic.
    db_user = user_model.User(email=user.email, hashed_password=hashed_password)
    
    db.add(db_user) # Adiciona o novo objeto de usuário à sessão.
    db.commit() # Salva (confirma) as mudanças no banco de dados.
    db.refresh(db_user) # Atualiza o objeto db_user com os dados do banco (como o ID gerado).
    return db_user
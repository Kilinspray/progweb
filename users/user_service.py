# users/user_service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from . import user_repository, user_model # Importa o repositório e os modelos

# O PORQUÊ: Serviço para criar um novo usuário, aplicando as regras de negócio.
def create_new_user(db: Session, user: user_model.UserCreate):
    # O PORQUÊ: REGRA DE NEGÓCIO: Não podemos ter dois usuários com o mesmo e-mail.
    # Primeiro, usamos o repositório para verificar se já existe um usuário com este e-mail. [cite: 259]
    db_user = user_repository.get_user_by_email(db, email=user.email)
    
    # O PORQUÊ: Se o usuário já existir, lançamos um erro HTTP claro para o cliente. [cite: 259]
    if db_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    # O PORQUÊ: Se a regra de negócio passar, chamamos o repositório para efetivamente
    # criar o usuário no banco de dados. [cite: 260]
    return user_repository.create_user(db=db, user=user)
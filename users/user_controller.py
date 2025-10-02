# users/user_controller.py

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from . import user_service, user_model # Importa o serviço e os modelos
from database import get_db # Importa nosso injetor de dependência do banco

# O PORQUÊ: APIRouter nos permite agrupar todas as rotas de "usuários"
# em um único lugar, mantendo o código organizado. [cite: 188]
router = APIRouter(prefix="/users", tags=["Users"])

# O PORQUÊ: @router.post define que esta função responderá a requisições HTTP POST para /users/.
# - response_model=user_model.UserPublic: Garante que a resposta sempre seguirá o formato do
#   schema UserPublic (sem a senha). [cite: 184]
# - status_code=status.HTTP_201_CREATED: Define o código de status HTTP para "Criado com Sucesso".
@router.post("/", response_model=user_model.UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(user: user_model.UserCreate, db: Session = Depends(get_db)):
    # O PORQUÊ: `user: user_model.UserCreate` - O FastAPI automaticamente valida o corpo da requisição
    # usando nosso schema Pydantic. Se os dados forem inválidos, ele já retorna um erro.
    # O PORQUÊ: `db: Session = Depends(get_db)` - Usa a injeção de dependência para obter
    # uma sessão com o banco de dados. [cite: 264]

    # O PORQUÊ: O controller apenas repassa os dados para a camada de serviço,
    # que contém a lógica real.
    return user_service.create_new_user(db=db, user=user)
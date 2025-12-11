# app/users/controller.py
from fastapi import APIRouter, HTTPException, status
from .model import UserCreate, UserPublic, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])

# Simulação de um banco de dados em memória com a nova estrutura
fake_db = {
    1: {"id": 1, "nome": "Pedro Silva", "email": "user1@example.com", "senha_hash": "hash_super_seguro_1", "moeda": "BRL"},
    2: {"id": 2, "nome": "Maria Souza", "email": "user2@example.com", "senha_hash": "hash_super_seguro_2", "moeda": "USD"},
}

@router.post("/", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    """
    Cria um novo usuário.
    """
    id_new = max(fake_db.keys() or [0]) + 1
    
    # Converte o modelo Pydantic para um dicionário
    new_user_data = user.model_dump()
    
    # Simula o "hashing" da senha
    # Em um projeto real, aqui você usaria uma biblioteca como 'passlib'
    new_user_data["senha_hash"] = f"hash_para_{new_user_data.pop('password')}"
    
    new_user_data["id"] = id_new
    fake_db[id_new] = new_user_data
    
    # Retorna um modelo UserPublic com os dados criados
    return UserPublic(**new_user_data)

@router.get("/", response_model=list[UserPublic])
def list_users():
    """
    Lista todos os usuários.
    """
    return [UserPublic(**user_data) for user_data in fake_db.values()]

@router.put("/{id_user}", response_model=UserPublic)
def update_user(id_user: int, user_update: UserUpdate):
    """
    Atualiza um usuário existente.
    """
    if id_user not in fake_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    stored_user_data = fake_db[id_user]
    update_data = user_update.model_dump(exclude_unset=True)

    # Se uma nova senha foi enviada, "hasheia" ela
    if "password" in update_data:
        update_data["senha_hash"] = f"hash_para_{update_data.pop('password')}"

    updated_user = stored_user_data.copy()
    updated_user.update(update_data)
    fake_db[id_user] = updated_user

    return UserPublic(**updated_user)

@router.delete("/{id_user}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id_user: int):
    """
    Deleta um usuário existente.
    """
    if id_user not in fake_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    del fake_db[id_user]
    return

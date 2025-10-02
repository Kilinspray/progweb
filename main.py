# main.py
from fastapi import FastAPI
from users import user_controller
from database import engine, Base

# O PORQUÊ: Esta linha instrui o SQLAlchemy a criar todas as tabelas
# (neste caso, a tabela 'users') no banco de dados, caso ainda não existam. [cite: 247, 248]
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Minha API")

# O PORQUÊ: Incluímos o roteador do nosso controller de usuários na aplicação principal.
# Isso "ativa" todos os endpoints que definimos em `user_controller.py`. [cite: 209, 248]
app.include_router(user_controller.router)

@app.get("/")
def read_root():
    return {"message": "API está no ar!"}
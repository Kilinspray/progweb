# app/main.py
from fastapi import FastAPI
from ..database import engine, Base 

# 1. Importa todos os seus controllers
from .users import controller as users_controller
from .roles import controller as roles_controller 
from .auth import controller as auth_controller 
from .accounts import controller as accounts_controller
from .categories import controller as categories_controller
from .transactions import controller as transactions_controller
from .transfers import controller as transfers_controller

# 2. Cria todas as tabelas (definidas em models.py) que herdam de 'Base'
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API do Meu Projeto", version="0.1.0")

# 3. Inclui os roteadores de cada módulo na aplicação principal
app.include_router(users_controller.router)
app.include_router(roles_controller.router) 
app.include_router(auth_controller.router)
app.include_router(accounts_controller.router)
app.include_router(categories_controller.router)
app.include_router(transactions_controller.router)
app.include_router(transfers_controller.router)

@app.get("/")
def read_root():
    return {"message": "API está no ar!"}
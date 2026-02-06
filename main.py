from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid

app = FastAPI()

# PERMISOS: Esto permite que tu login en Vercel hable con este servidor
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Luego lo cambiaremos por tu URL de Vercel por seguridad
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo de datos para el Login
class LoginData(BaseModel):
    email: str
    password: str

# RUTA DE LOGIN: Aquí es donde Vercel enviará los datos
@app.post("/login")
async def login(data: LoginData):
    # Lógica de ejemplo: En el futuro esto consultará tu base de datos
    # Por ahora, generamos un ID único estilo Messenger
    user_id = str(uuid.uuid4())
    
    print(f"Usuario {data.email} ha iniciado sesión. ID generado: {user_id}")
    
    return {
        "status": "success",
        "message": "Login exitoso",
        "user_id": user_id,
        "username": data.email.split('@')[0] # Usamos el nombre del correo como nick
    }

@app.get("/")
def read_root():
    return {"status": "Motor Central Operativo"}
    
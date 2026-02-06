from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid

app = FastAPI()

# --- CONFIGURACIÓN DE CORS ---
# Esto es vital para que tu página en Vercel pueda hablar con Railway
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción puedes poner ["https://chat-iejm.vercel.app"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- MODELOS DE DATOS ---
class LoginRequest(BaseModel):
    email: str
    password: str

# --- RUTAS ---

@app.get("/")
async def root():
    """Ruta de prueba para verificar que el motor está vivo"""
    return {"status": "online", "message": "Motor Central Python Operativo"}

@app.post("/login")
async def login(user_data: LoginRequest):
    """Ruta para procesar el inicio de sesión"""
    try:
        # Por ahora, aceptamos cualquier login para pruebas
        # En el siguiente paso, conectaremos esto a una Base de Datos
        
        # Generamos un ID único estilo Messenger/UUID
        unique_id = str(uuid.uuid4())
        
        # Extraemos un nombre de usuario sencillo del email
        username = user_data.email.split('@')[0]
        
        print(f"DEBUG: Intento de login de {user_data.email}")
        
        return {
            "status": "success",
            "user_id": unique_id,
            "username": username,
            "message": "Acceso autorizado por el motor central"
        }
        
    except Exception as e:
        print(f"ERROR: {e}")
        raise HTTPException(status_code=500, detail="Error interno del motor")

# Para ejecutar localmente (opcional): uvicorn main:app --reload

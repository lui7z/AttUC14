from fastapi import FastAPI, HTTPException
import json
import os

app = FastAPI()

BANCO_JSON = "banco.json"

def carregar_dados():
    if not os.path.exists(BANCO_JSON):
        return {"servicos": []}
    
    with open(BANCO_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/")
def rota_inicial():
    return {"Rodou lisinho, Parabéns viu seu cocô"}

@app.get("/servicos")
def listar_servicos():
    try:
        dados = carregar_dados()
        return dados
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao ler banco de dados: {str(e)}")
from fastapi import FastAPI, HTTPException
from github import Github, Auth
import os
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Dict
from analyzer_logic import calculate_health_score

load_dotenv()
app = FastAPI(title="Repo Health Analyzer API")

# --- Esquemas de Datos (El contrato) ---
class Metrics(BaseModel):
    readme: bool
    license: bool
    tests: bool
    active: bool
    has_issues: bool

class RepoAnalysis(BaseModel):
    total_score: int
    metrics: Metrics

class ApiResponse(BaseModel):
    repo: str
    status: str
    data: RepoAnalysis

# --- Configuración ---
auth = Auth.Token(os.getenv("GITHUB_TOKEN"))
g = Github(auth=auth)

# --- Endpoint con validación ---
@app.get("/analyze/{owner}/{repo_name}", response_model=ApiResponse)
def analyze_repo(owner: str, repo_name: str):
    try:
        repo = g.get_repo(f"{owner}/{repo_name}")
        analysis = calculate_health_score(repo)
        
        # FastAPI validará automáticamente que 'analysis' 
        # cumpla con la estructura 'RepoAnalysis'
        return {
            "repo": repo.full_name,
            "status": "success",
            "data": analysis
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Repositorio no encontrado: {str(e)}")
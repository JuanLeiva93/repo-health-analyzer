from pydantic import BaseModel
from typing import Dict

# Definimos el esquema para las métricas
class Metrics(BaseModel):
    readme: bool
    license: bool
    tests: bool
    active: bool
    has_issues: bool

# Definimos el esquema para el análisis completo
class RepoAnalysis(BaseModel):
    total_score: int
    metrics: Metrics

# Definimos el esquema de la respuesta final
class ApiResponse(BaseModel):
    repo: str
    status: str
    data: RepoAnalysis
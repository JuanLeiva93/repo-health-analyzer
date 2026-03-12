import sys
import os
import pytest
from unittest.mock import MagicMock

# Añadimos la raíz del proyecto al path para que Python encuentre analyzer_logic
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analyzer_logic import calculate_health_score

def test_calculate_health_score_success():
    # 1. Creamos un mock del repositorio (simulamos un repo con todo perfecto)
    mock_repo = MagicMock()
    mock_repo.full_name = "User/TestRepo"
    
    # Configuramos el comportamiento del mock
    mock_repo.get_readme.return_value = True
    mock_repo.get_license.return_value = True
    # Simulamos contenido de carpeta para que encuentre 'tests'
    mock_content = MagicMock()
    mock_content.name = "tests"
    mock_repo.get_contents.return_value = [mock_content]
    
    mock_repo.has_issues = True
    
    # Simulamos el commit para que pase la prueba de actividad
    mock_commit = MagicMock()
    # Fecha reciente
    from datetime import datetime, timezone
    mock_commit.commit.author.date = datetime.now(timezone.utc)
    mock_repo.get_commits.return_value = [mock_commit]
    
    # 2. Ejecutamos la lógica
    result = calculate_health_score(mock_repo)
    
    # 3. Verificamos resultados
    assert result["total_score"] > 0
    assert result["metrics"]["readme"] is True
    assert result["metrics"]["license"] is True
    assert result["metrics"]["tests"] is True
    assert len(result["recommendations"]) == 0 # Debería estar limpio
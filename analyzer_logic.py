from datetime import datetime, timedelta, timezone

def calculate_health_score(repo):
    score = 0
    metrics = {}

    # 1. README
    try:
        repo.get_readme()
        score += 30
        metrics["readme"] = True
    except:
        metrics["readme"] = False

    # 2. Licencia
    try:
        if repo.get_license():
            score += 20
            metrics["license"] = True
    except:
        metrics["license"] = False

    # 3. Tests
    try:
        contents = [c.name for c in repo.get_contents("")]
        if any(name in ['tests', 'test', 'spec'] for name in contents):
            score += 20
            metrics["tests"] = True
        else:
            metrics["tests"] = False
    except:
        metrics["tests"] = False

    # 4. Actividad
    try:
        last_commit = repo.get_commits()[0].commit.author.date
        if last_commit > datetime.now(timezone.utc) - timedelta(days=90):
            score += 15
            metrics["active"] = True
        else:
            metrics["active"] = False
    except:
        metrics["active"] = False

    # 5. Issues
    metrics["has_issues"] = repo.has_issues
    if repo.has_issues:
        score += 15

    return {"total_score": score, "metrics": metrics}
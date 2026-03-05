import sys
from pathlib import Path

# Evita problemas de imports en CI
sys.path.append(str(Path(__file__).resolve().parents[1]))

from app import app

def test_root():
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
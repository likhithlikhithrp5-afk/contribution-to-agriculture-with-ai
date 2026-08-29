import torch
import sklearn
import fastapi
import sqlalchemy
from backend.app.core.config import settings

def test_imports_and_environment():
    assert fastapi.__version__ is not None
    assert sqlalchemy.__version__ is not None
    assert sklearn.__version__ is not None
    assert torch.__version__ is not None

def test_settings_loaded():
    assert settings.APP_NAME == "AgriMind AI"
    assert "sqlite" in settings.DATABASE_URL
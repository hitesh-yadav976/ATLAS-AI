import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root))

from app.config import settings

config = settings()
print("AWS region:", config.aws_region)
print("AWS credentials configured:", bool(config.aws_access_key_id and config.aws_secret_access_key))
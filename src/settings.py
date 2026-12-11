import os
import pathlib
_env = pathlib.Path(".env")
if _env.exists():
    with open(_env) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, _, v = line.partition("=")
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'\''"))

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL_DEFAULT = os.getenv("MODEL_DEFAULT", "gpt-4o-mini")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "4000"))
DEBUG = os.getenv("DEBUG", "true").lower() == "true"

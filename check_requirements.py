
import importlib.metadata

requirements = [
    "fastapi",
    "uvicorn",
    "pydantic",
    "mysql",
    "sqlalchemy"
]

for package in requirements:
    try:
        version = importlib.metadata.version(package)
        print(f"[INSTALLED] {package} - Version: {version}")
    except importlib.metadata.PackageNotFoundError:
        print(f"[MISSING] {package} - Not installed")

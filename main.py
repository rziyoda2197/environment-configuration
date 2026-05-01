from pydantic import BaseSettings

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str
    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_USER: str
    DATABASE_PASSWORD: str
    DATABASE_NAME: str

    class Config:
        env_file = ".env"

settings = Settings()
```

```python
# .env fayli
PROJECT_NAME="My Project"
DATABASE_HOST="localhost"
DATABASE_PORT=5432
DATABASE_USER="myuser"
DATABASE_PASSWORD="mypassword"
DATABASE_NAME="mydatabase"

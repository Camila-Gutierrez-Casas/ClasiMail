import os
from dataclasses import dataclass

from dotenv import find_dotenv, load_dotenv

# Carga el .env único de la raíz del repo sin sobreescribir variables ya definidas.
load_dotenv(find_dotenv())


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    JWT_SECRET: str
    JWT_EXPIRE_MINUTES: int
    TOKEN_ENCRYPTION_KEY: str
    MS_CLIENT_ID: str
    MS_CLIENT_SECRET: str
    MS_TENANT: str
    MS_REDIRECT_URI: str
    FRONTEND_URL: str
    SEED_ADMIN_EMAIL: str
    SEED_ADMIN_PASSWORD: str
    SEED_SECRETARIA_EMAIL: str
    SEED_SECRETARIA_PASSWORD: str


def load_settings() -> Settings:
    env = os.environ.get
    return Settings(
        DATABASE_URL=env("DATABASE_URL", ""),
        JWT_SECRET=env("JWT_SECRET", ""),
        JWT_EXPIRE_MINUTES=int(env("JWT_EXPIRE_MINUTES", "60")),
        TOKEN_ENCRYPTION_KEY=env("TOKEN_ENCRYPTION_KEY", ""),
        MS_CLIENT_ID=env("MS_CLIENT_ID", ""),
        MS_CLIENT_SECRET=env("MS_CLIENT_SECRET", ""),
        MS_TENANT=env("MS_TENANT", "common"),
        MS_REDIRECT_URI=env("MS_REDIRECT_URI", "http://localhost:8000/api/v1/microsoft/callback"),
        FRONTEND_URL=env("FRONTEND_URL", "http://localhost:5173"),
        SEED_ADMIN_EMAIL=env("SEED_ADMIN_EMAIL", ""),
        SEED_ADMIN_PASSWORD=env("SEED_ADMIN_PASSWORD", ""),
        SEED_SECRETARIA_EMAIL=env("SEED_SECRETARIA_EMAIL", ""),
        SEED_SECRETARIA_PASSWORD=env("SEED_SECRETARIA_PASSWORD", ""),
    )


settings = load_settings()

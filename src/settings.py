from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    api_host: str
    api_port: int
    api_reload: bool
    api_origins: str

    class Config:
        env_file = ".env"


settings = Settings()
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    vivacapi_base_url: str = "http://localhost:8000"
    mcp_host: str = "127.0.0.1"
    mcp_port: int = 8080


settings = Settings()

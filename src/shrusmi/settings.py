from pydantic import HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SHRUSMI_", env_file=".env", extra="ignore")

    source_url: HttpUrl = HttpUrl("http://localhost:8000")

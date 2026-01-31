"""Simple configuration for the app.

Pydantic v2 moved `BaseSettings` to a separate package; this project only
needs a `VERSION` value, so keep a minimal settings holder to avoid
adding extra dependencies.
"""

class Settings:
    VERSION: str = "1.0.0"


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_name: str = "postgres"
    db_user: str = "postgres"
    db_pass: str = "postgres"

    # test_db_name: str = "test-postgres"
    # test_db_user: str = "test-postgres"
    # test_db_pass: str = "test-postgres"

    model_config = SettingsConfigDict(env_file=".env")


# settings = Settings()

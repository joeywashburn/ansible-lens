from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    DATABASE_URL: str = "postgresql://ansible_lens:ansible_lens_password@db:5432/ansible_lens"
    PORT: int = 8000
    APP_NAME: str = "Ansible Lens"

    # Platform configuration - can be AWX, OLAM, or custom
    PLATFORM_NAME: str = "OLAM"  # Oracle Linux Automation Manager
    PLATFORM_SHORT_NAME: str = "OLAM"
    PLATFORM_DOCS_URL: str = "https://docs.oracle.com/en/operating-systems/oracle-linux/automation-manager/"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

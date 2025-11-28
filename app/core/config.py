"""
Application Configuration
환경변수 기반 설정 관리
"""

from functools import lru_cache
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    애플리케이션 설정
    .env 파일에서 환경변수를 로드합니다
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    # ============================================
    # Application Settings
    # ============================================
    APP_NAME: str = "AI Portfolio Agent Service"
    APP_VERSION: str = "1.0.0"
    ENV_TYPE: str = "development"
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    LOG_LEVEL: str = "INFO"
    DEBUG: bool = True

    # ============================================
    # LLM API Keys
    # ============================================
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-pro"

    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4-turbo-preview"

    # ============================================
    # Embedding Settings
    # ============================================
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384
    EMBEDDING_BATCH_SIZE: int = 32

    # ============================================
    # Qdrant Vector Database
    # ============================================
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str = ""
    QDRANT_COLLECTION_NAME: str = "ai_portfolio_documents"
    QDRANT_VECTOR_SIZE: int = 384
    QDRANT_DISTANCE_METRIC: str = "Cosine"

    # ============================================
    # PostgreSQL Database
    # ============================================
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "ai_agent_service"
    POSTGRES_USER: str = "dev_user"
    POSTGRES_PASSWORD: str = "dev_password"
    DATABASE_URL: str = ""

    # ============================================
    # Redis Cache
    # ============================================
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: str = ""
    REDIS_DB: int = 0
    REDIS_KEY_PREFIX: str = "ai-agent:"
    REDIS_SSL: bool = False
    REDIS_CACHE_TTL: int = 3600

    # ============================================
    # Document Processing
    # ============================================
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    CHUNKING_STRATEGY: str = "recursive"
    ALLOWED_FILE_EXTENSIONS: str = ".txt,.md,.pdf,.docx,.html,.json,.csv"
    MAX_FILE_SIZE_MB: int = 10
    MAX_FILES_PER_UPLOAD: int = 10

    # ============================================
    # LangGraph Agent Settings
    # ============================================
    AGENT_MAX_ITERATIONS: int = 10
    AGENT_TIMEOUT_SECONDS: int = 300
    AGENT_TEMPERATURE: float = 0.7
    AGENT_MAX_TOKENS: int = 2048

    # ============================================
    # RAG Settings
    # ============================================
    RAG_TOP_K: int = 5
    RAG_SCORE_THRESHOLD: float = 0.7
    RAG_RERANK_ENABLED: bool = True

    # ============================================
    # Security & CORS
    # ============================================
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8080",
    ]
    ALLOWED_METHODS: List[str] = ["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"]
    ALLOWED_HEADERS: List[str] = ["*"]

    # ============================================
    # Computed Properties
    # ============================================
    @property
    def database_url_computed(self) -> str:
        """
        DATABASE_URL이 설정되지 않았으면 자동 생성
        """
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return (
            f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    @property
    def allowed_extensions_list(self) -> List[str]:
        """
        허용된 파일 확장자 리스트
        """
        return [ext.strip() for ext in self.ALLOWED_FILE_EXTENSIONS.split(",")]


@lru_cache()
def get_settings() -> Settings:
    """
    설정 싱글톤 인스턴스 반환 (캐싱)
    """
    return Settings()

"""
FastAPI Application Entry Point
AI Portfolio Agent Service 메인 애플리케이션
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import get_settings
from app.core.logging import setup_logging
from app.api.v1.routes import health, chat, rag, documents


# 설정 로드
settings = get_settings()

# 로깅 설정
setup_logging(settings.LOG_LEVEL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    애플리케이션 생명주기 관리
    시작 시 초기화 작업 수행
    종료 시 정리 작업 수행
    """
    # Startup
    print("🚀 Starting AI Portfolio Agent Service...")
    print(f"📝 Environment: {settings.ENV_TYPE}")
    print(f"🔧 Log Level: {settings.LOG_LEVEL}")

    # TODO: 벡터 DB 연결 초기화
    # TODO: 임베딩 모델 로드
    # TODO: LLM 클라이언트 초기화

    yield

    # Shutdown
    print("🛑 Shutting down AI Portfolio Agent Service...")
    # TODO: 리소스 정리


# FastAPI 애플리케이션 생성
app = FastAPI(
    title=settings.APP_NAME,
    description="FastAPI + LangGraph 기반의 AI Agent 서비스 (Hexagonal Architecture)",
    version=settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)


# CORS 미들웨어 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health Check 엔드포인트
@app.get("/health", tags=["Health"])
async def health_check():
    """
    서비스 상태 확인
    """
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENV_TYPE,
    }


# 루트 엔드포인트
@app.get("/", tags=["Root"])
async def root():
    """
    API 루트
    """
    return {
        "message": "Welcome to AI Portfolio Agent Service",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "health": "/health",
    }


# API v1 라우터 등록
# TODO: 각 라우터 구현 후 활성화
# app.include_router(health.router, prefix="/api/v1", tags=["Health"])
# app.include_router(chat.router, prefix="/api/v1", tags=["Chat"])
# app.include_router(rag.router, prefix="/api/v1/rag", tags=["RAG"])
# app.include_router(documents.router, prefix="/api/v1/documents", tags=["Documents"])


# 에러 핸들러
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    전역 예외 핸들러
    """
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": str(exc) if settings.DEBUG else "An unexpected error occurred",
        },
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )

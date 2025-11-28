# 🤖 AI Portfolio Agent Service

FastAPI + LangGraph 기반의 AI Agent 서비스입니다. Hexagonal Architecture를 적용하여 확장 가능하고 유지보수가 용이한 구조로 설계되었습니다.

## 📋 목차

- [특징](#-특징)
- [아키텍처](#-아키텍처)
- [시작하기](#-시작하기)
- [API 문서](#-api-문서)
- [개발](#-개발)
- [배포](#-배포)
- [테스트](#-테스트)

## ✨ 특징

### 🏗️ 아키텍처
- **Hexagonal Architecture** (Ports & Adapters Pattern)
- **Domain-Driven Design** 원칙 적용
- **Clean Code** & **SOLID** 원칙 준수

### 🤖 AI/ML 기능
- **LangGraph** 기반 에이전트 워크플로우
- **RAG** (Retrieval-Augmented Generation) 시스템
- **벡터 검색** (Qdrant Vector Database)
- **하이브리드 검색** (Semantic + BM25)

### 🔧 기술 스택
- **Backend**: FastAPI, Python 3.11+
- **AI Framework**: LangChain, LangGraph
- **Vector DB**: Qdrant
- **Cache**: Redis
- **Database**: PostgreSQL
- **Embedding**: sentence-transformers, Google Gemini
- **LLM**: Google Gemini, OpenAI (선택)

### 📊 운영
- **Docker** & **Docker Compose** 지원
- **CI/CD** (GitHub Actions → Google Cloud Run)
- **모니터링** & **로깅**
- **테스트** 커버리지 (Unit, Integration, E2E)

## 🏗️ 아키텍처

### Hexagonal Architecture (포트 & 어댑터)

```
┌─────────────────────────────────────────────────────────────┐
│                         Inbound Adapters                     │
│                  (API/Web - FastAPI Routes)                  │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer                         │
│              (Use Cases & Business Logic)                    │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              LangGraph Agents                        │   │
│  │  ┌─────────────────────────────────────────────┐   │   │
│  │  │         Domain Layer (Core)                 │   │   │
│  │  │  • Entities                                 │   │   │
│  │  │  • Domain Services                          │   │   │
│  │  │  • Ports (Interfaces)                       │   │   │
│  │  └─────────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────┘   │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Outbound Adapters                         │
│         (Qdrant, Redis, PostgreSQL, LLM APIs)                │
└─────────────────────────────────────────────────────────────┘
```

### 디렉토리 구조

```
ai-portfolio-agent/
├── app/
│   ├── api/                    # API Layer (Inbound Adapters)
│   │   └── v1/
│   │       ├── routes/         # FastAPI 라우터
│   │       └── dependencies.py # 의존성 주입
│   ├── core/                   # 핵심 설정
│   │   ├── config.py           # 환경 설정
│   │   ├── security.py         # 보안/인증
│   │   └── logging.py          # 로깅 설정
│   ├── domain/                 # Domain Layer (핵심 비즈니스 로직)
│   │   ├── entities/           # 도메인 엔티티
│   │   ├── ports/              # 포트 인터페이스
│   │   │   ├── inbound/        # Use Case 인터페이스
│   │   │   └── outbound/       # Repository/Service 인터페이스
│   │   └── services/           # 도메인 서비스
│   ├── application/            # Application Layer
│   │   ├── usecases/           # Use Case 구현
│   │   ├── dto/                # Data Transfer Objects
│   │   └── services/           # Application Services
│   ├── infrastructure/         # Infrastructure Layer (Outbound Adapters)
│   │   ├── adapters/
│   │   │   ├── qdrant/         # Qdrant Vector DB
│   │   │   ├── embeddings/     # Embedding Models
│   │   │   └── llm/            # LLM Providers
│   │   ├── persistence/        # Database
│   │   └── external/           # External APIs
│   ├── agents/                 # LangGraph Agents
│   │   ├── workflows/          # Agent Workflows (StateGraph)
│   │   ├── nodes/              # Workflow Nodes
│   │   └── tools/              # Agent Tools
│   └── main.py                 # FastAPI Application
├── tests/
│   ├── unit/                   # 단위 테스트
│   ├── integration/            # 통합 테스트
│   └── e2e/                    # End-to-End 테스트
├── .github/
│   └── workflows/              # CI/CD
├── .env.example                # 환경변수 예시
├── requirements.txt            # Python 의존성
├── Dockerfile                  # Docker 이미지
├── docker-compose.yml          # Docker Compose
└── README.md
```

## 🚀 시작하기

### 사전 요구사항

- Python 3.11+
- Docker & Docker Compose
- Google Gemini API Key (필수)
- Qdrant Cloud 계정 또는 로컬 Qdrant (선택)

### 1. 환경 설정

```bash
# 레포지토리 클론
git clone https://github.com/yourusername/ai-portfolio-agent.git
cd ai-portfolio-agent

# 환경변수 설정
cp .env.example .env
# .env 파일을 열어서 필요한 값들을 설정하세요

# 필수 환경변수:
# - GEMINI_API_KEY: Google Gemini API 키
# - QDRANT_URL: Qdrant Vector DB URL (로컬: http://localhost:6333)
```

### 2. Docker로 실행 (권장)

```bash
# 전체 서비스 시작 (AI Agent + Qdrant + PostgreSQL + Redis)
docker-compose up -d

# 로그 확인
docker-compose logs -f ai-agent

# 서비스 중지
docker-compose down

# 데이터까지 삭제
docker-compose down -v
```

### 3. 로컬 개발 환경

```bash
# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 개발 서버 시작 (Hot Reload)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. 서비스 확인

```bash
# Health Check
curl http://localhost:8000/health

# API 문서 (Swagger UI)
open http://localhost:8000/docs

# OpenAPI Spec
open http://localhost:8000/openapi.json
```

## 📚 API 문서

### 주요 엔드포인트

#### 🏥 Health Check
```http
GET /health
```

#### 💬 Chat (LangGraph Agent)
```http
POST /api/v1/chat
Content-Type: application/json

{
  "message": "안녕하세요, 이력서에 대해 질문이 있어요",
  "session_id": "optional-session-id"
}
```

#### 🔍 RAG Query
```http
POST /api/v1/rag/query
Content-Type: application/json

{
  "query": "프로젝트 경험에 대해 알려주세요",
  "top_k": 5,
  "score_threshold": 0.7
}
```

#### 📄 Document Upload
```http
POST /api/v1/documents/upload
Content-Type: multipart/form-data

file: <file>
metadata: {"category": "resume"}
```

#### 📋 List Documents
```http
GET /api/v1/documents
```

### 📖 Swagger UI

API 문서는 Swagger UI에서 확인할 수 있습니다:
```
http://localhost:8000/docs
```

## 🛠️ 개발

### 코드 포매팅 & Linting

```bash
# Black (코드 포매팅)
black app tests

# Ruff (Linting)
ruff check app tests --fix

# MyPy (타입 체크)
mypy app --ignore-missing-imports
```

### Pre-commit Hooks

```bash
# Pre-commit 설치
pip install pre-commit
pre-commit install

# 수동 실행
pre-commit run --all-files
```

## 🧪 테스트

### 전체 테스트 실행

```bash
# 모든 테스트 실행
pytest

# 커버리지 포함
pytest --cov=app --cov-report=html
```

### 테스트 유형별 실행

```bash
# 단위 테스트만
pytest tests/unit/

# 통합 테스트만
pytest tests/integration/

# E2E 테스트만
pytest tests/e2e/
```

### 테스트 환경 설정

테스트 실행 전 테스트용 서비스를 시작합니다:

```bash
# Docker로 테스트 서비스 시작
docker-compose -f docker-compose.test.yml up -d

# 테스트 실행
pytest

# 테스트 서비스 정리
docker-compose -f docker-compose.test.yml down -v
```

## 🚀 배포

### Google Cloud Run 배포

#### GitHub Actions (자동 배포)

1. **GitHub Secrets 설정** (Repository Settings → Secrets)

```yaml
# GCP 관련
GCP_PROJECT_ID: your-gcp-project-id
GCP_SA_KEY: base64-encoded-service-account-json
GCP_AI_AGENT_SERVICE_NAME: ai-agent-service
GCP_AI_REGION: asia-northeast3

# API Keys
GEMINI_API_KEY: your_gemini_api_key
QDRANT_URL: https://your-qdrant-cluster.qdrant.io
QDRANT_API_KEY: your_qdrant_api_key

# Database
POSTGRES_URL: postgresql://user:pass@host:port/db
REDIS_HOST: your-redis-host
REDIS_PASSWORD: your-redis-password
```

2. **배포 트리거**

```bash
# Staging 브랜치에 푸시하면 자동 배포
git push origin staging

# Main 브랜치에 푸시하면 프로덕션 배포
git push origin main
```

#### 수동 배포

```bash
# GCP 인증
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Cloud Run에 배포
gcloud run deploy ai-agent-service \
  --source . \
  --platform managed \
  --region asia-northeast3 \
  --allow-unauthenticated \
  --set-env-vars="GEMINI_API_KEY=xxx,QDRANT_URL=xxx"
```

### Docker Hub 배포

```bash
# 이미지 빌드
docker build -t yourusername/ai-agent-service:latest .

# Docker Hub에 푸시
docker push yourusername/ai-agent-service:latest

# 배포 환경에서 실행
docker pull yourusername/ai-agent-service:latest
docker run -d -p 8000:8000 --env-file .env yourusername/ai-agent-service:latest
```

## 📊 모니터링

### 로그 확인

```bash
# Docker Compose 로그
docker-compose logs -f ai-agent

# 특정 시간 이후 로그
docker-compose logs --since 10m ai-agent

# Cloud Run 로그 (GCP)
gcloud run services logs read ai-agent-service --region asia-northeast3
```

### Health Check

```bash
# Local
curl http://localhost:8000/health

# Production
curl https://ai-agent-service-xxx.run.app/health
```

## 🔧 문제 해결

### 자주 묻는 질문

**Q: Qdrant 연결 오류가 발생합니다**
```bash
# Qdrant가 실행 중인지 확인
docker-compose ps qdrant

# Qdrant 로그 확인
docker-compose logs qdrant

# Qdrant 재시작
docker-compose restart qdrant
```

**Q: 임베딩 모델 다운로드가 느립니다**
```bash
# 모델 캐시 디렉토리 확인
ls -la ~/.cache/huggingface

# 수동으로 모델 다운로드
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

**Q: 메모리 부족 오류가 발생합니다**
```bash
# Docker 메모리 제한 증가 (docker-compose.yml)
services:
  ai-agent:
    deploy:
      resources:
        limits:
          memory: 4G
```

## 🤝 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 라이선스

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 문의

- **GitHub Issues**: [Issues](https://github.com/yourusername/ai-portfolio-agent/issues)

---

Built with ❤️ using Hexagonal Architecture & LangGraph

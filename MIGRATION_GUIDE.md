# 🚀 AI Portfolio Agent - Migration Guide

## 📋 개요

AI_Portfolio 프로젝트에서 AI Agent 기능을 별도의 레포지토리로 분리하는 가이드입니다.

**분리 대상**: `AI_PortFolio/ai-service` → `AI_portfolio_agent` (새 레포지토리)

**목적**:
- FastAPI + LangGraph 기반의 독립적인 AI Agent 서비스 구축
- Hexagonal Architecture 유지 및 개선
- Frontend와 API 통신으로 연동

---

## 🏗️ 새 레포지토리 구조

### 생성된 파일 및 디렉토리

```
AI_portfolio_agent/
├── app/
│   ├── __init__.py                     ✅ 생성됨
│   ├── main.py                         ✅ 생성됨 (FastAPI 앱)
│   ├── core/
│   │   ├── __init__.py                 ✅ 생성됨
│   │   ├── config.py                   ✅ 생성됨 (환경설정)
│   │   └── logging.py                  ✅ 생성됨 (로깅)
│   ├── api/                            ✅ 디렉토리 생성됨
│   │   └── v1/
│   │       ├── __init__.py             ✅ 생성됨
│   │       └── routes/
│   │           └── __init__.py         ✅ 생성됨
│   ├── domain/                         ✅ 디렉토리 생성됨
│   │   ├── entities/
│   │   ├── ports/
│   │   │   ├── inbound/
│   │   │   └── outbound/
│   │   └── services/
│   ├── application/                    ✅ 디렉토리 생성됨
│   │   ├── usecases/
│   │   ├── dto/
│   │   └── services/
│   ├── infrastructure/                 ✅ 디렉토리 생성됨
│   │   ├── adapters/
│   │   │   ├── qdrant/
│   │   │   ├── embeddings/
│   │   │   └── llm/
│   │   ├── persistence/
│   │   └── external/
│   └── agents/                         ✅ 디렉토리 생성됨
│       ├── workflows/
│       ├── nodes/
│       └── tools/
├── tests/                              ✅ 디렉토리 생성됨
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── .github/
│   └── workflows/
│       ├── staging-deploy.yml          ✅ 생성됨 (GCP Cloud Run)
│       └── test.yml                    ✅ 생성됨 (테스트 & 린팅)
├── .env.example                        ✅ 생성됨 (환경변수 예시)
├── .gitignore                          ✅ 이미 존재함
├── requirements.txt                    ✅ 생성됨 (Python 의존성)
├── Dockerfile                          ✅ 생성됨 (프로덕션)
├── docker-compose.yml                  ✅ 생성됨 (로컬 개발)
├── README.md                           ✅ 업데이트됨 (완전한 문서)
└── MIGRATION_GUIDE.md                  ✅ 생성됨 (이 파일)
```

---

## 📦 다음 단계: 코드 마이그레이션

### Phase 1: Domain Layer 마이그레이션

기존 `AI_PortFolio/ai-service/demo/domain/entities/`에서 다음 파일들을 복사:

```bash
# 복사할 파일 목록
AI_PortFolio/ai-service/demo/domain/entities/
├── document.py          → app/domain/entities/document.py
├── chunk.py             → app/domain/entities/chunk.py
├── embedding.py         → app/domain/entities/embedding.py
├── query.py             → app/domain/entities/query.py
├── rag_response.py      → app/domain/entities/rag_response.py
├── search_result.py     → app/domain/entities/search_result.py
└── batch_job.py         → app/domain/entities/batch_job.py
```

**Port 인터페이스**:
```bash
AI_PortFolio/ai-service/demo/domain/ports/outbound/
├── document_repository_port.py     → app/domain/ports/outbound/
├── chunk_repository_port.py        → app/domain/ports/outbound/
├── embedding_model_port.py         → app/domain/ports/outbound/
├── vector_store_port.py            → app/domain/ports/outbound/
├── llm_port.py                     → app/domain/ports/outbound/
```

### Phase 2: Application Layer 마이그레이션

```bash
# Use Cases
AI_PortFolio/ai-service/demo/application/usecases/
├── document/            → app/application/usecases/document/
├── embedding/           → app/application/usecases/embedding/
├── rag_query/           → app/application/usecases/rag_query/
└── text_splitter/       → app/application/usecases/text_splitter/
```

### Phase 3: Infrastructure Layer 마이그레이션

```bash
# Adapters (Outbound)
AI_PortFolio/ai-service/demo/infrastructure/adapters/outbound/
└── qdrant/              → app/infrastructure/adapters/qdrant/

# 새로 작성 필요:
# - app/infrastructure/adapters/embeddings/sentence_transformer_adapter.py
# - app/infrastructure/adapters/llm/gemini_adapter.py
```

### Phase 4: LangGraph Agents 작성 (새로 구현)

```bash
# 새로 작성할 LangGraph Workflows
app/agents/workflows/
├── rag_workflow.py              # RAG 워크플로우
├── chat_workflow.py             # 대화형 에이전트
└── document_processing_workflow.py  # 문서 처리

app/agents/nodes/
├── retriever_node.py            # 검색 노드
├── generator_node.py            # 응답 생성 노드
└── reranker_node.py             # 재순위 노드

app/agents/tools/
├── search_tool.py               # 검색 도구
└── document_tool.py             # 문서 처리 도구
```

### Phase 5: API Routes 작성

```bash
# FastAPI 라우터
app/api/v1/routes/
├── health.py                    # 헬스체크
├── chat.py                      # 채팅 (LangGraph)
├── rag.py                       # RAG 쿼리
└── documents.py                 # 문서 관리
```

---

## 🔧 설정 가이드

### 1. 환경변수 설정

```bash
cd C:\Users\ljj02\Desktop\dev\AI_portfolio_agent

# .env 파일 생성
cp .env.example .env

# 필수 환경변수 설정 (.env 파일 편집)
GEMINI_API_KEY=your_gemini_api_key_here
QDRANT_URL=http://localhost:6333
```

### 2. Docker로 로컬 테스트

```bash
# 전체 서비스 시작 (AI Agent + Qdrant + PostgreSQL + Redis)
docker-compose up -d

# 로그 확인
docker-compose logs -f ai-agent

# Health Check
curl http://localhost:8000/health

# API 문서 확인
open http://localhost:8000/docs
```

### 3. 로컬 개발 환경

```bash
# 가상환경 생성
python -m venv venv
venv\Scripts\activate  # Windows

# 의존성 설치
pip install -r requirements.txt

# 개발 서버 시작
uvicorn app.main:app --reload --port 8000
```

---

## 🚀 배포 설정

### GitHub Secrets 설정

Repository Settings → Secrets and variables → Actions → New repository secret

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

# Database (선택사항)
POSTGRES_URL: postgresql://user:pass@host:port/db
REDIS_HOST: your-redis-host
REDIS_PASSWORD: your-redis-password
```

### 배포 트리거

```bash
# Staging 배포
git checkout staging
git push origin staging

# Production 배포
git checkout main
git push origin main
```

---

## 🔗 Frontend 연동

### API 엔드포인트 변경

기존 Frontend 코드에서 AI 서비스 URL 변경:

```typescript
// Before (기존 AI_Portfolio)
const AI_SERVICE_URL = 'http://localhost:7860';  // Gradio

// After (새 AI Agent Service)
const AI_SERVICE_URL = 'http://localhost:8000';  // FastAPI
```

### API 클라이언트 예시

```typescript
// frontend/src/entities/ai-agent/api/aiAgentApi.ts
import axios from 'axios';

const API_BASE_URL = process.env.VITE_AI_AGENT_URL || 'http://localhost:8000';

export const aiAgentApi = {
  // RAG 쿼리
  async queryRAG(query: string, topK: number = 5) {
    const response = await axios.post(`${API_BASE_URL}/api/v1/rag/query`, {
      query,
      top_k: topK,
      score_threshold: 0.7,
    });
    return response.data;
  },

  // 채팅
  async chat(message: string, sessionId?: string) {
    const response = await axios.post(`${API_BASE_URL}/api/v1/chat`, {
      message,
      session_id: sessionId,
    });
    return response.data;
  },

  // 문서 업로드
  async uploadDocument(file: File, metadata?: any) {
    const formData = new FormData();
    formData.append('file', file);
    if (metadata) {
      formData.append('metadata', JSON.stringify(metadata));
    }

    const response = await axios.post(
      `${API_BASE_URL}/api/v1/documents/upload`,
      formData,
      {
        headers: { 'Content-Type': 'multipart/form-data' },
      }
    );
    return response.data;
  },
};
```

---

## ✅ 체크리스트

### 초기 설정
- [x] 새 레포지토리 디렉토리 구조 생성
- [x] .env.example 파일 생성
- [x] requirements.txt 작성
- [x] Dockerfile 작성
- [x] docker-compose.yml 작성
- [x] GitHub Actions CI/CD 설정
- [x] README.md 작성
- [x] 기본 FastAPI 앱 구조 생성

### 코드 마이그레이션 (다음 작업)
- [ ] Domain Layer 코드 복사 및 조정
- [ ] Application Layer 코드 복사 및 조정
- [ ] Infrastructure Adapters 마이그레이션
- [ ] LangGraph Workflows 작성
- [ ] API Routes 구현
- [ ] 테스트 코드 작성

### 통합 및 배포
- [ ] 로컬 Docker 테스트
- [ ] Frontend API 클라이언트 작성
- [ ] Frontend-Agent 통합 테스트
- [ ] Staging 환경 배포
- [ ] Production 환경 배포

---

## 📚 참고 문서

- **아키텍처 가이드**: [README.md](README.md)
- **환경변수 설정**: [.env.example](.env.example)
- **API 문서**: `http://localhost:8000/docs` (서비스 실행 후)
- **Docker 가이드**: [docker-compose.yml](docker-compose.yml)
- **CI/CD 가이드**: [.github/workflows/staging-deploy.yml](.github/workflows/staging-deploy.yml)

---

## 🆘 문제 해결

### "ModuleNotFoundError" 발생 시
```bash
# PYTHONPATH 설정
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# 또는 개발 모드로 설치
pip install -e .
```

### Qdrant 연결 오류
```bash
# Qdrant 컨테이너 상태 확인
docker-compose ps qdrant

# Qdrant 로그 확인
docker-compose logs qdrant

# Qdrant 재시작
docker-compose restart qdrant
```

### Docker 빌드 오류
```bash
# 캐시 없이 재빌드
docker-compose build --no-cache

# 볼륨 초기화
docker-compose down -v
docker-compose up -d
```

---

**작성일**: 2025-01-23
**최종 업데이트**: 2025-01-23
**작성자**: AI Agent (Claude)

# 용어집 (Terminology Glossary)

> 번역 작업 시 용어 일관성을 유지하기 위한 용어 등록 및 관리 템플릿.
> 최초 등장 시 용어를 등록하고 이후 동일한 영어 원어는 동일한 번역어로 통일한다.

---

## 사용 원칙

1. **최초 등록**: 원서에서 처음 등장하는 용어는 즉시 이 용어집에 등록한다.
2. **일관성 유지**: 한 번 등록된 용어는 번역문 전체에서 동일한 번역어를 사용한다.
3. **문맥 우선**: 동일 용어라도 문맥상 의미가 확연히 다른 경우 별도 항목으로 등록한다 (예: capital[자금] / capital[수도]).
4. **동의어 주의**: 유사하지만 다른 용어(let, allow, permit)는 구분하여 번역한다.
5. **신규 용어**: 정착되지 않은 외래어는 원어를 병기한다 (예: "스테이크홀더(stakeholder)").

---

## 용어 등록 템플릿

```
| 영어 원어 | 한국어 번역어 | 비고 | 최초 등장 |
|-----------|---------------|------|-----------|
| [English] | [Korean]      | [Note / Context] | p.00 |
```

### 등록 예시

| 영어 원어 | 한국어 번역어 | 비고 | 최초 등장 |
|-----------|---------------|------|-----------|
| stakeholder | 이해관계자 | 주주보다 넓은 개념 | p.23 |
| leverage | 활용하다 | 동사. '레버리지하다' 지양 | p.45 |
| framework | 프레임워크 | 개념적 틀. '체계' 지양 | p.12 |
| engage | 참여시키다 | 고객 참여 맥락 | p.67 |
| implement | 구현하다 | 시스템/계획 실행 | p.34 |
| scalable | 확장 가능한 | 기술/비즈니스 맥락 | p.89 |
| agile | 애자일 | 방법론명, 고유명사 처리 | p.15 |
| roadmap | 로드맵 | 전략 계획 | p.78 |
| paradigm shift | 패러다임 전환 | 관점의 근본적 변화 | p.56 |
| best practice | 모범 사례 | 최고 관행 지양 | p.23 |

---

## 동의어 구분

유사하지만 엄격히 구분해야 할 용어들:

| 용어 A | 용어 B | 구분 기준 |
|--------|--------|-----------|
| allow (허용하다) | permit (허가하다) | allow는 묵인/방임, permit은 명시적 허가 |
| objective (목표) | goal (목적) | objective는 구체적, goal은 추상적 |
| method (방법) | methodology (방법론) | method는 구체적 기법, methodology는 체계적 학문 |
| concept (개념) | notion (관념) | concept은 체계적, notion은 직관적 |
| strategy (전략) | tactic (전술) | strategy는 장기, tactic은 단기 |

---

## IT/기술 번역 일반 용어

> Kubernetes 외에 기술 번역에서 자주 등장하는 일반 용어.

### Infrastructure & Platform

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| server | 서버 | |
| client | 클라이언트 | |
| application | 애플리케이션 | 줄여서 앱 |
| software | 소프트웨어 | |
| system | 시스템 | |
| platform | 플랫폼 | |
| service | 서비스 | K8s 서비스와 구분 필요 |
| instance | 인스턴스 | |
| environment | 환경 | 개발/스테이징/운영 환경 |

### Data & Storage

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| database | 데이터베이스 | DB로 약칭 |
| data | 데이터 | |
| cache | 캐시 | |
| backup | 백업 | |
| restore | 복원 | 복구와 구분 |
| query | 쿼리 | |
| schema | 스키마 | |
| migration | 마이그레이션 | |

### Networking

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| network | 네트워크 | |
| protocol | 프로토콜 | |
| port | 포트 | |
| host | 호스트 | |
| domain | 도메인 | |
| URL | URL | 원어 그대로 |
| endpoint | 엔드포인트 | K8s 엔드포인트와 구분 필요 |
| firewall | 방화벽 | |
| proxy | 프록시 | K8s에서는 프락시 사용 |

### API & Integration

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| API | API | 원어 그대로 |
| SDK | SDK | 원어 그대로 |
| library | 라이브러리 | |
| framework | 프레임워크 | |
| middleware | 미들웨어 | |
| integration | 통합 | |
| interface | 인터페이스 | |

### DevOps & CI/CD

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| pipeline | 파이프라인 | |
| deployment | 배포 | K8s 디플로이먼트와 구분 필요 |
| release | 릴리스 | |
| version | 버전 | |
| build | 빌드 | |
| test | 테스트 | |
| debug | 디버깅 | |
| monitor | 모니터링 | |
| logging | 로깅 | |
| alert | 알림 | |
| incident | 인시던트 | |

### Security

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| authentication | 인증 | |
| authorization | 인가 | |
| encryption | 암호화 | |
| certificate | 인증서 | K8s 인증서와 구분 필요 |
| token | 토큰 | |
| secret | 시크릿 | K8s 시크릿과 구분 필요 |
| credential | 자격증명 | 크리덴셜 지양 |
| vulnerability | 취약점 | |

### General Technical

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| configuration | 구성 | 설정과 혼용 가능 |
| dependency | 의존성 | |
| module | 모듈 | |
| component | 컴포넌트 | K8s 컴포넌트와 구분 필요 |
| feature | 기능 | 피처 지양 |
| bug | 버그 | |
| issue | 이슈 | |
| fix | 수정 | |
| refactor | 리팩터링 | |
| optimize | 최적화 | |
| performance | 성능 | |
| scalability | 확장성 | |
| availability | 가용성 | |
| reliability | 안정성 | |
| latency | 지연 시간 | |
| throughput | 처리량 | |
| resource | 리소스 | K8s 리소스와 구분 필요 |
| allocation | 할당 | |
| provisioning | 프로비저닝 | |
| orchestration | 오케스트레이션 | |
| automation | 자동화 | |
| observability | 관측성 | |
| telemetry | 텔레메트리 | |
| trace | 추적 | K8s 추적과 구분 필요 |
| metric | 메트릭 | |
| log | 로그 | |

---

## 용어집 템플릿 (서적별)

### 프로젝트 정보

- **서명(원서)**: ________________________________
- **저자**: ________________________________
- **번역 시작일**: ________________________________
- **번역 완료일**: ________________________________

### 등록 예시 (IT/비즈니스 도서 기준)

| # | 영어 원어 | 한국어 번역어 | 비고 | 최초 등장 |
|---|-----------|---------------|------|-----------|
| 1 | disruption | 파괴 | '파괴적 혁신' 맥락. '교란' 지양 | p.5 |
| 2 | unicorn | 유니콘 | 기업 가치 10억 달러 이상 스타트업 | p.12 |
| 3 | pivot | 피벗 | 사업 방향 전환. '회전' 지양 | p.18 |
| 4 | burn rate | 번 레이트 | 자금 소진율. 한글 병기 가능 | p.24 |
| 5 | due diligence | 실사 | 'Due Diligence' 원어 병기 지양 | p.31 |
| 6 | exit strategy | 출구 전략 | 투자 회수 전략 | p.37 |
| 7 | moat | 해자 | 경쟁 우위. '경제적 해자' 맥락 | p.42 |
| 8 | network effect | 네트워크 효과 | 사용자 증가에 따른 가치 상승 | p.48 |
| 9 | friction | 마찰 | 저항/장애물 의미. '찰과상' 지양 | p.53 |
| 10 | flywheel | 플라이휠 | 상호 강화 선순환 구조 | p.59 |

---

## 업데이트 로그

| 일자 | 변경 내용 | 작업자 |
|------|----------|--------|
| 2026-07-24 | IT/기술 일반 용어 70+개 추가 (11개 카테고리) | |
| YYYY-MM-DD | 용어집 최초 생성 | |

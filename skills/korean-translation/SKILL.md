---
name: korean-translation
description: "IT·클라우드·소프트웨어 엔지니어링 기술 문서의 영한(English→Korean) 번역, 검토 및 품질 검증 전문 가이드. 쿠버네티스 공식 한글화 용어 및 표준 IT 용어를 준수하며, 내부적으로 humanize-korean을 연계하여 번역투(A-Category)와 AI 상투어를 제거한 자연스러운 한국어 기술 문서를 작성한다. \"영어로 된 기술 문서 번역해줘\", \"쿠버네티스 문서 한글화해줘\", \"번역투 고쳐줘\", \"기술 번역 검토해줘\" 등의 요청에 사용."
license: MIT
version: 1.1.0
metadata:
  category: translation
  locale: ko-KR
  dependencies:
    - humanize-korean
---

# Korean Technical Translation: IT·클라우드 기술 번역 & 휴머나이징 가이드

공식 쿠버네티스(kubernetes.io/ko) 문서화 표준 및 IT/소프트웨어 엔지니어링 표준 용어집을 기반으로 한 영한 기술 번역 가이드다.
단순 직역을 넘어, **`humanize-korean`**을 파이프라인 내부에서 연계하여 번역투와 AI 흔적을 제거한 최고 품질의 자연스러운 한국어 기술 문서를 완성한다.

## Contents

- 4대 핵심 철칙 — 번역 품질의 기본 원칙
- 5단계 번역 & 품질 워크플로우 — 번역부터 휴머나이징·검수까지 파이프라인
- 핵심 용어 및 표기 규칙 — 용어, 표기, 문체 규칙
- 번역 & Humanizing Before / After 예시 — 전후 비교 예시
- 레퍼런스 가이드 맵 — 참고 파일별 용도
- 사용 가이드 — 사용 절차
- reference/ — 쿠버네티스 용어, 조동사 매핑, PDF/OCR 규칙, 문장부호, 문체, 용어집
- scripts/ — translation-check.sh 번역 점검 스크립트

---

## 4대 핵심 철칙 (Core Principles)

1. **기술적 정확성 및 의미 보존 (Technical Fidelity)**
   - 사실, 수치, 논리적 조건절(if/when/unless), 에러 메시지, 코드 스니펫은 100% 원문 의도를 보존한다.
2. **공식 용어 단일 진실 공급원 (Single Source of Truth)**
   - 쿠버네티스/클라우드 용어는 kubernetes.io 공식 한국어 번역 및 본 스킬의 용어집을 최우선 기준으로 삼는다.
3. **내화(Domestication) 전략 & 번역투 제거**
   - 원문의 어순이나 전치사 구조에 얽매이지 않고 한국어 화자에게 자연스러운 문장 구조로 재구성한다.
4. **기술 문서 가드레일 준수 (Technical Guardrails)**
   - Humanizing 단계에서도 기술 고유명사, 코드 식별자, 마크다운 링크, 공식 용어 병기는 절대 훼손하지 않는다.

---

## 5단계 번역 & 품질 워크플로우 (The 5-Stage Pipeline)

```mermaid
flowchart TD
    A[Stage 1: 원문 분석 & 용어 추출] --> B[Stage 2: 정확성 중심 초벌 번역]
    B --> C[Stage 3: humanize-korean 연계 정제]
    C --> D[Stage 4: translation-check.sh & 품질 감사]
    D --> E[Stage 5: 최종 납품 & 변경 리포트]
```

### Stage 1: 원문 분석 및 용어/가드레일 지정 (Analysis & Guardrails)
- **문서 장르 식별**: 공식 문서, 아키텍처 가이드, 튜토리얼/하우투, API 레퍼런스, 기술 블로그 등 파악.
- **용어집 매핑**:
  - 쿠버네티스/클라우드 용어 → [`reference/kubernetes-terminology.md`](reference/kubernetes-terminology.md)
  - 일반 IT/CS 용어 → [`reference/terminology-glossary.md`](reference/terminology-glossary.md)
- **Do-NOT Touch 영역 분리**:
  - 백틱(` `) 인라인 코드, 코드 블록, YAML/JSON 필드명
  - CLI 명령어(`kubectl apply`, `docker run` 등), 플래그, 환경 변수
  - 업계 표준 영문 약어(API, DNS, TLS, RBAC, CNI, CSI, CRD 등)
  - 마크다운 링크 URL 및 파일 경로

### Stage 2: 정확성 중심 초벌 번역 (Draft Translation)
- **내화 원칙 적용**: 영어식 수동태를 능동형/무주어 능동문으로 전환.
- **어조(Tone/Register) 선택**:
  - **기본값 (공식 기술 문서/가이드)**: **해라체(~다, ~한다)** — 일관된 설명조
  - **사용자 요청 시**: 해요체(~해요, ~합니다) 등 지정된 어조 적용
- **서법 조동사 뉘앙스 매핑**:
  - [`reference/modal-verb-mapping.md`](reference/modal-verb-mapping.md)를 참조하여 may/might/must/should/can의 인식적(epistemic) vs 당위적(deontic) 뉘앙스 구분 번역.
- **문장 분절**: 60자 이상의 복문이나 관계대명사절은 간결한 단문으로 분리.

### Stage 3: `humanize-korean` 연계 정밀 정제 (Humanizing & Polishing)

초벌 번역 후, **`humanize-korean` 스킬(Claude Code 플러그인 `humanize-korean:humanize-korean`)을 호출(Invoke)하여** 탐지 및 윤문을 적용한다. 플러그인이 없는 환경(Codex·OpenCode)에서는 `korean-humanizer`를 대신 사용한다. 번역투와 AI 냄새를 완전히 걷어낸다.

#### 1) 집중 제거 대상 패턴 (humanize-korean Catalog)
- **A계열 (번역투 S1/S2)**:
  - **A-1~3 (전치사 직역 조사)**: `~을 통해` → `~로/동사 활용`, `~에 대해/관해` → `~을/를`, `~에 있어서` → `~에서/생략`.
  - **A-7 (have 직역)**: `중요성을 가지다`, `의미를 가지다` → `중요하다`, `의미가 있다`.
  - **A-8~9 (피동/이중피동)**: `~되어지다`, `~에 의해 생성된다` → `~가 생성한다`, `~를 만든다`.
  - **A-16 (대명사 남발)**: `그것은(it)`, `그들은(they)`, `그(he)` 기계적 직역 삭제 또는 대상 명사로 교체.
  - **A-17 (복수 접미사)**: 불필요한 `~들` 남발 억제.
  - **A-18 (관계절 좌향 수식)**: 긴 수식절을 앞뒤 문장으로 분절.
- **C계열 (구두점)**:
  - 접속어/연결어미 뒤 불필요한 쉼표(`,`) 제거 (예: `하지만,`, `따라서,` → `하지만`, `따라서`).
  - 영어식 쌍반점(`;`) 및 불필요한 콜론(`:`) 정리 ([`reference/punctuation-rules.md`](reference/punctuation-rules.md) 준수).
- **E/F계열 (AI 상투어)**:
  - 과장된 의의 부여(`시사하는 바가 크다`, `새로운 지평을 열다`), 판박이 3단 나열식 서술 정리.

#### 2) 기술 번역 특화 가드레일 (Technical Guardrails for Humanizer)
> ⚠️ **주의**: 기술 번역에서 `humanize-korean`을 적용할 때는 다음 제약을 엄격히 준수한다:
- **용어 원칙 보존**: 음차 번역어 + 영문 괄호 병기(예: `디플로이먼트(Deployment)`, `인그레스(Ingress)`)는 AI 흔적으로 오판하여 괄호를 임의 삭제하지 않는다.
- **과도한 구어체/사견 억제**: `humanize-korean` 호출 시 장르는 리포트로 지정한다. 기술 문서에 맞지 않는 1인칭 사견이나 구어체 슬랭은 넣지 않고, **단단하고 명확한 기술 문서 톤**을 유지한다.
- **의미 변경률 30% 이내 준수**: 문장 구조 개선은 철저히 원문의 기술적 사실 범위 내에서만 수행한다.

### Stage 4: 품질 검증 및 자동화 검사 (Audit & Verification)
- **자동화 스크립트 실행**:
  ```bash
  ./skills/korean-translation/scripts/translation-check.sh <번역파일.md> --verbose
  ```
- **검사 기준**:
  - 해라체 일관성 (위반 0건)
  - `~에 의해`, `~에 있어서`, `되어지다` 등 번역투 위반 0건
  - `translation-check.sh`의 Total Violations = 0
  - `humanize-korean` 품질 등급: **A등급** (S1 잔존 0건, S2 잔존 2건 이하)

### Stage 5: 최종 납품 및 변경 리포트 (Delivery)
- 완성된 고품질 한국어 번역문 제공
- 주요 기술 용어 매핑 내역 및 의사결정 요약 (필요시)

---

## 핵심 용어 및 표기 규칙 (Terminology & Styling Rules)

### 1. 한글 음차 우선 (Transliteration First)
핵심 개념은 영어 원문 그대로 쓰지 않고 공식 한글 표기를 사용한다:
- Pod → **파드**
- Service → **서비스**
- Deployment → **디플로이먼트**
- Cluster → **클러스터**
- Namespace → **네임스페이스**
- Node → **노드**

### 2. 모호성 해소를 위한 영문 괄호 병기 (Parenthetical English)
문서에서 해당 용어가 처음 등장하거나 혼동 소지가 있을 때 영문을 괄호로 병기한다:
- **인그레스(Ingress)**
- **컨피그맵(ConfigMap)**
- **시크릿(Secret)**
- **테인트(Taints)** 및 **톨러레이션(Tolerations)**
- **스테이트풀셋(StatefulSet)**
- **데몬셋(DaemonSet)**

### 3. 영문 유지 표준 용어 (Keep English When Standard)
업계 공통 표준 약어 및 식별자는 영문 대문자를 유지한다:
- **API, DNS, TLS, PKI, RBAC, CRUD**
- **kubectl, kubelet, kubeadm, etcd, CoreDNS**
- **CSI, CNI, CRI**
- **HPA, VPA, CRD**
- YAML/JSON 스펙 필드명: `spec.containers`, `metadata.name`

### 4. 문장 내 영한 혼용(Mixed Scripts) 방지
- ❌ `Deployment의 롤링 업데이트를 수행합니다.` (조사 앞에 영문 노출)
- ✅ `디플로이먼트의 롤링 업데이트를 수행한다.`
- ✅ `디플로이먼트(Deployment)의 롤링 업데이트를 수행한다.` (첫 등장 병기 허용)

---

## 번역 & Humanizing Before / After 예시

### 예시 1: 클라우드 네이티브 아키텍처 설명
- **영어 원문**:
  > *By utilizing ConfigMaps, applications can be decoupled from configuration artifacts, which allows them to have better portability across different environments.*
- **기계적 번역 (번역투 + AI 흔적)**:
  > ConfigMap들을 활용하는 것을 통해, 애플리케이션들은 설정 아티팩트들로부터 분리되어질 수 있으며, 이것은 그것들이 서로 다른 환경들에 걸쳐 더 나은 이식성을 가지도록 허용합니다.
- **korean-translation + humanizer 적용 후**:
  > 컨피그맵(ConfigMap)을 활용하면 애플리케이션과 설정 아티팩트를 분리할 수 있다. 이에 따라 다양한 환경에서도 애플리케이션의 이식성이 높아진다.

### 예시 2: 고가용성 및 복구 메커니즘
- **영어 원문**:
  > *When a node failure is detected by the control plane, the pods running on that node are automatically evicted and recreated on healthy nodes.*
- **기계적 번역 (수동태 남발)**:
  > 노드 장애가 컨트롤 플레인에 의해 감지되어질 때, 그 노드 상에서 실행 중인 파드들은 자동으로 축출되어지고 건강한 노드들 상에서 재생성됩니다.
- **korean-translation + humanizer 적용 후**:
  > 컨트롤 플레인이 노드 장애를 감지하면, 해당 노드에서 실행되던 파드를 자동으로 축출하고 정상 노드에 다시 생성한다.

---

## 레퍼런스 가이드 맵 (Reference Files)

| 파일 경로 | 내용 요약 | 활용 시점 |
| :--- | :--- | :--- |
| [`reference/kubernetes-terminology.md`](reference/kubernetes-terminology.md) | 쿠버네티스/클라우드 용어 300+개 공식 대역표 | K8s 용어 번역 시 최우선 확인 |
| [`reference/terminology-glossary.md`](reference/terminology-glossary.md) | 일반 IT/CS/엔지니어링 70+개 대역표 | 일반 기술 용어 표준화 |
| [`reference/style-guide.md`](reference/style-guide.md) | 내화 전략, 해라체, 능동형, 긴 문장 분절 가이드 | 번역 문체 및 구문 구성 시 |
| [`reference/punctuation-rules.md`](reference/punctuation-rules.md) | 한글 맞춤법 문장부호 (콜론, 세미콜론, 따옴표 등) | 문장부호 정밀 교정 시 |
| [`reference/modal-verb-mapping.md`](reference/modal-verb-mapping.md) | 조동사(may, must, should, can 등) 뉘앙스 매핑 | 기술적 요구수준(MUST/SHOULD 등) 번역 시 |
| [`reference/pdf-image-ocr-rules.md`](reference/pdf-image-ocr-rules.md) | 다이어그램/그림 OCR 텍스트 블록 번역 포맷 | 기술 도표 번역 시 |
| [`scripts/translation-check.sh`](scripts/translation-check.sh) | 번역 품질 자동화 검사 CLI 스크립트 | 최종 산출물 검증 시 |

---

## 사용 가이드 (Usage Protocol)

1. **용어 확인**: 대상 분야에 따라 `reference/kubernetes-terminology.md` 또는 `reference/terminology-glossary.md` 확인.
2. **초벌 번역**: 내화 전략과 해라체(`~다`)를 적용하여 기술적 정확성을 담보한 초벌 번역 생성.
3. **휴머나이징**: `humanize-korean`의 A계열(번역투), C계열(구두점), E/F계열(AI 상투어) 패턴을 적용하여 군더더기 없는 자연스러운 한국어로 정제. (단, 기술 용어 괄호 병기 및 코드는 철저히 보호).
4. **자가 검증**: `./scripts/translation-check.sh <파일명>` 실행 후 지적 사항 무결점(Violations: 0) 달성.
5. **완료**: 최종 결과물 및 필요시 주요 용어 대역표 전달.

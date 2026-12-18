# UML 편집기 가이드 (eGovFrame 4.3)

## 개요

eGovFrame IDE는 UML 다이어그램 작성을 위한 **AmaterasUML** 플러그인을 제공한다.  
Use Case, Class, Sequence, Activity Diagram 등 주요 UML 다이어그램을 Eclipse 내에서 직접 작성할 수 있다.

---

## 1. AmaterasUML 개요

| 항목 | 내용 |
|------|------|
| **도구명** | AmaterasUML |
| **제공 기능** | UML Class Diagram, UML Sequence Diagram 지원 이클립스 플러그인 |
| **라이선스** | Eclipse Public License |
| **통합 방식** | eGovFrame 경량 개발환경에 기본 포함 |

---

## 2. 지원 다이어그램 유형

| 다이어그램 | 확장자 | 설명 |
|-----------|--------|------|
| **Class Diagram** | `.cld` | 클래스 간 관계, 속성, 메서드 표현 |
| **Sequence Diagram** | `.sqd` | 객체 간 메시지 흐름/상호작용 표현 |
| **Use Case Diagram** | `.ucd` | 시스템 기능과 사용자 상호작용 표현 |
| **Activity Diagram** | `.acd` | 업무 흐름, 알고리즘 절차 표현 |

---

## 3. UML 다이어그램 생성 방법

### Class Diagram 생성

```
File > New > Other > AmaterasUML > Class Diagram
또는
프로젝트 우클릭 > New > Other > AmaterasUML > Class Diagram
```

1. 파일명 입력 (예: `SampleService.cld`)
2. **Finish** 클릭
3. 클래스 다이어그램 편집기 열림

### Class Diagram 편집

**팔레트 도구 활용:**

| 도구 | 용도 |
|------|------|
| Class | 클래스 추가 |
| Interface | 인터페이스 추가 |
| Association | 연관 관계 |
| Dependency | 의존 관계 |
| Generalization | 상속 (is-a 관계) |
| Realization | 구현 관계 |
| Aggregation | 집합 관계 |
| Composition | 합성 관계 |
| Note | 주석 |

### Java 클래스에서 Class Diagram 생성

기존 Java 소스 코드로부터 클래스 다이어그램을 역공학으로 생성:

1. 클래스 다이어그램 편집기 열기
2. **패키지 익스플로러**에서 `.java` 파일 선택
3. 선택한 파일을 **드래그 앤 드롭**으로 편집기에 놓기
4. 클래스 구조가 자동으로 다이어그램에 추가됨

---

## 4. Class Diagram 활용 예시

### eGovFrame MVC 레이어 구조 표현

```
┌─────────────────────────────────────────────────┐
│  <<Controller>>                                 │
│  SampleController                               │
│  ─────────────────────────────────────────────  │
│  - sampleService: SampleService                 │
│  ─────────────────────────────────────────────  │
│  + list(Model): String                          │
│  + view(String, Model): String                  │
└──────────────────┬──────────────────────────────┘
                   │ uses
                   ▼
┌──────────────────────────────────────────────────┐
│  <<Interface>>                                   │
│  SampleService                                   │
│  ──────────────────────────────────────────────  │
│  + selectSampleList(): List<SampleVO>            │
│  + selectSample(String): SampleVO                │
└───────────────────┬──────────────────────────────┘
                    │ realizes
                    ▼
┌──────────────────────────────────────────────────┐
│  <<Service>>                                     │
│  SampleServiceImpl                               │
│  ──────────────────────────────────────────────  │
│  - sampleDAO: SampleDAO                          │
│  ──────────────────────────────────────────────  │
│  + selectSampleList(): List<SampleVO>            │
└──────────────────────────────────────────────────┘
```

---

## 5. Sequence Diagram 생성 및 활용

### 생성 방법

```
File > New > Other > AmaterasUML > Sequence Diagram
파일명 입력 (예: SampleFlow.sqd) → Finish
```

### Sequence Diagram 편집

**팔레트 도구:**

| 도구 | 용도 |
|------|------|
| Lifeline | 참여 객체/시스템 추가 |
| Message | 동기 메시지 |
| Return | 반환 메시지 |
| Self Call | 자기 자신 호출 |
| Fragment | 조건/반복 프레임 |

### eGovFrame CRUD 흐름 Sequence 예시

```
Client          Controller      Service         DAO             DB
  │                 │               │               │               │
  │──GET /list─────>│               │               │               │
  │                 │──selectList()─>│               │               │
  │                 │               │──selectList()──>│               │
  │                 │               │               │──SELECT * ────>│
  │                 │               │               │<───ResultSet───│
  │                 │               │<──List<VO>────│               │
  │                 │<──List<VO>────│               │               │
  │<──list.jsp─────│               │               │               │
```

---

## 6. Use Case Diagram

시스템 기능과 Actor의 상호작용을 표현한다.

### 생성 방법

```
File > New > Other > AmaterasUML > Use Case Diagram
파일명 입력 (예: SystemUseCase.ucd) → Finish
```

### 팔레트 도구

| 도구 | 용도 |
|------|------|
| Actor | 시스템 사용자/외부 시스템 |
| UseCase | 시스템 기능 단위 |
| Association | Actor-UseCase 연결 |
| Include | 포함 관계 |
| Extend | 확장 관계 |
| System Boundary | 시스템 경계 |

### 예시: 게시판 시스템

```
         ┌─────────── 게시판 시스템 ───────────┐
[사용자]──│──(게시글 목록 조회)                │
  │      │──(게시글 작성)──<<include>>──(로그인 확인)
  │      │──(게시글 수정)──<<include>>──(본인 확인)
  │      │──(게시글 삭제)──<<include>>──(본인 확인)
  │      └───────────────────────────────────┘
[관리자]──(게시글 관리)
         (회원 관리)
```

---

## 7. 다이어그램 내보내기

AmaterasUML에서 작성한 다이어그램을 이미지로 내보낼 수 있다:

1. 다이어그램 편집기에서 **우클릭**
2. **Export as Image** 선택
3. 파일 형식 선택 (PNG, BMP)
4. 저장 위치 선택 → **Save**

---

## 8. 협업을 위한 UML 파일 관리

```
src/
└── main/
    └── resources/
        └── uml/
            ├── class/
            │   ├── SampleDomain.cld     # 도메인 클래스 다이어그램
            │   └── ServiceLayer.cld     # 서비스 레이어
            ├── sequence/
            │   ├── CreateFlow.sqd       # 등록 흐름
            │   └── SearchFlow.sqd       # 조회 흐름
            └── usecase/
                └── SystemUseCase.ucd    # 시스템 유스케이스
```

> **팁**: UML 파일(`.cld`, `.sqd`, `.ucd`)을 Git에 커밋하여 팀원 간 공유하면 설계 협업에 효과적이다.

---

## 9. AmaterasUML 설치 (수동 설치 시)

eGovFrame IDE에 포함되어 있으나, 별도 Eclipse 환경에 설치 시:

```
Eclipse > Help > Install New Software
Work with: AmaterasUML Update Site
  - https://amateras.osdn.jp/cgi-bin/page.cgi?p=AmaterasUML
```

---

## 참고

- eGovFrame 개발자 환경 소개: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.0:client
- AmaterasUML 공식 사이트: https://amateras.osdn.jp/cgi-bin/page.cgi?p=AmaterasUML
- eGovFrame Implementation Tool: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3

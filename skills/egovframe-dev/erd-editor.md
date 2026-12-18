# ERD 편집기 가이드 (eGovFrame 4.3)

## 개요

eGovFrame IDE는 **DBIO (Database Input/Output) Editor** 및 ERD 편집기를 제공하여 데이터베이스 모델링을 지원한다.  
논리적 데이터 모델(LDM)과 물리적 데이터 모델(PDM)을 시각적으로 설계하고, DDL 스크립트를 생성할 수 있다.

---

## 1. ERD 편집기 개요

| 항목 | 내용 |
|------|------|
| **도구명** | eGovFrame ERD Editor (DBIO Editor) |
| **제공 기능** | 논리/물리 모델 작성, 관계 설정, DDL 생성 |
| **지원 DB** | Oracle, MySQL, MariaDB, PostgreSQL, HSQLDB, Tibero 등 |
| **통합 방식** | eGovFrame 통합 개발환경에 포함 |

---

## 2. ERD 파일 생성

### 새 ERD 파일 생성

```
File > New > Other > eGovFrame > ERD Editor
또는
프로젝트 우클릭 > New > Other > eGovFrame > ERD Editor
```

1. 파일 위치 선택 (예: `src/main/resources/erd/`)
2. 파일명 입력 (예: `sample_erd.erd`)
3. **Finish** 클릭

### ERD 파일 열기

기존 `.erd` 파일을 더블클릭하거나:
```
파일 우클릭 > Open With > ERD Editor
```

---

## 3. 논리 모델 (Logical Data Model)

### 논리 모델 작성 원칙

논리 모델은 **업무 관점**에서 데이터 구조를 표현한다:
- 엔티티(Entity): 업무에서 관리되는 객체
- 속성(Attribute): 엔티티의 특성
- 관계(Relationship): 엔티티 간 연관성

### 논리 모델 편집기 팔레트

| 도구 | 용도 |
|------|------|
| Entity | 엔티티(업무 개체) 추가 |
| Attribute | 엔티티에 속성 추가 |
| Relationship | 엔티티 간 관계 설정 |
| Identifier | 식별자(PK) 설정 |
| Note | 주석 추가 |

### 엔티티 예시 (게시판 도메인)

```
┌──────────────────────────────┐
│  [엔티티] 게시판              │
│  ─────────────────────────── │
│  PK 게시판_ID (NUMBER)       │
│  ─────────────────────────── │
│  게시판_제목 (VARCHAR2)       │
│  게시판_내용 (CLOB)           │
│  등록자_ID (VARCHAR2)         │
│  등록_일시 (TIMESTAMP)        │
│  수정_일시 (TIMESTAMP)        │
└──────────────────────────────┘

┌──────────────────────────────┐
│  [엔티티] 사용자              │
│  ─────────────────────────── │
│  PK 사용자_ID (VARCHAR2)     │
│  ─────────────────────────── │
│  사용자_명 (VARCHAR2)         │
│  이메일 (VARCHAR2)            │
│  비밀번호 (VARCHAR2)          │
│  가입_일시 (TIMESTAMP)        │
└──────────────────────────────┘

관계: 사용자 ──작성── 게시판 (1:N)
```

---

## 4. 물리 모델 (Physical Data Model)

### 논리 → 물리 모델 변환

논리 모델 완성 후 물리 모델로 전환:
1. ERD 편집기에서 **논리 모델 탭** 선택
2. 전체 또는 일부 엔티티 선택
3. 메뉴: **ERD > Generate Physical Model**
4. 대상 데이터베이스 선택 (Oracle, MySQL 등)

### 물리 모델 요소

| 논리 모델 | 물리 모델 |
|---------|---------|
| 엔티티 | 테이블 (Table) |
| 속성 | 컬럼 (Column) |
| 식별자 | PK, FK, UK |
| 관계 | FK 제약조건 |

### 물리 테이블 예시

```sql
-- Oracle 물리 모델 기준
CREATE TABLE TB_BOARD (
    BOARD_ID    NUMBER          NOT NULL,
    TITLE       VARCHAR2(200)   NOT NULL,
    CONTENT     CLOB,
    REG_USER_ID VARCHAR2(20)    NOT NULL,
    REG_DATE    TIMESTAMP       DEFAULT SYSDATE NOT NULL,
    UPD_DATE    TIMESTAMP,
    CONSTRAINT PK_BOARD PRIMARY KEY (BOARD_ID),
    CONSTRAINT FK_BOARD_USER
        FOREIGN KEY (REG_USER_ID)
        REFERENCES TB_USER(USER_ID)
);

CREATE TABLE TB_USER (
    USER_ID     VARCHAR2(20)    NOT NULL,
    USER_NM     VARCHAR2(100)   NOT NULL,
    EMAIL       VARCHAR2(100),
    PASSWORD    VARCHAR2(256)   NOT NULL,
    REG_DATE    TIMESTAMP       DEFAULT SYSDATE NOT NULL,
    CONSTRAINT PK_USER PRIMARY KEY (USER_ID)
);
```

---

## 5. DDL 스크립트 생성

### DDL 내보내기

물리 모델에서 DDL 스크립트 자동 생성:

1. 물리 모델 다이어그램 편집기에서 **우클릭**
2. **Export DDL** 선택
3. 데이터베이스 유형 선택
4. 저장 위치 및 파일명 지정 → **Finish**

### 생성되는 DDL 구성

```sql
-- 생성 순서: 참조되는 테이블 먼저
CREATE TABLE TB_USER (
    USER_ID     VARCHAR2(20)    NOT NULL,
    -- ...
    CONSTRAINT PK_USER PRIMARY KEY (USER_ID)
);

CREATE TABLE TB_BOARD (
    BOARD_ID    NUMBER          NOT NULL,
    -- ...
    CONSTRAINT PK_BOARD PRIMARY KEY (BOARD_ID),
    CONSTRAINT FK_BOARD_USER FOREIGN KEY (REG_USER_ID)
        REFERENCES TB_USER(USER_ID)
);

-- 인덱스
CREATE INDEX IDX_BOARD_USER ON TB_BOARD(REG_USER_ID);
CREATE INDEX IDX_BOARD_DATE ON TB_BOARD(REG_DATE);
```

---

## 6. 데이터베이스 역공학 (Reverse Engineering)

기존 DB 스키마에서 ERD를 자동 생성:

1. **데이터 소스 연결** 설정 (Window > Show View > DB Browser)
2. DB 연결 정보 입력 (드라이버, URL, 사용자/비밀번호)
3. 연결 후 테이블 선택
4. 메뉴: **ERD > Reverse Engineer**
5. 선택한 테이블로부터 ERD 자동 생성

---

## 7. ERD 파일 관리 권장 구조

```
src/
└── main/
    └── resources/
        └── erd/
            ├── logical/
            │   └── domain_logical.erd    # 논리 모델
            ├── physical/
            │   └── domain_physical.erd   # 물리 모델 (DB별)
            └── ddl/
                ├── oracle/
                │   └── create_tables.sql # Oracle DDL
                └── mysql/
                    └── create_tables.sql # MySQL DDL
```

---

## 8. eGovFrame 표준 테이블 명명 규칙

| 구분 | 규칙 | 예시 |
|------|------|------|
| 테이블 | `TB_` prefix | `TB_BOARD`, `TB_USER` |
| 컬럼 | 대문자 스네이크케이스 | `USER_ID`, `REG_DATE` |
| PK | `PK_테이블명` | `PK_BOARD` |
| FK | `FK_테이블명_참조테이블명` | `FK_BOARD_USER` |
| 인덱스 | `IDX_테이블명_컬럼명` | `IDX_BOARD_DATE` |
| 시퀀스 | `SEQ_테이블명` | `SEQ_BOARD` |

---

## 9. MyBatis 매퍼와 연동

ERD에서 설계한 테이블 기반으로 MyBatis Mapper 생성:

```xml
<!-- ERD 물리 모델 기반 Mapper -->
<mapper namespace="boardDAO">
    <!-- TB_BOARD 테이블 기반 -->
    <resultMap id="boardResultMap" type="egovframework.example.board.service.BoardVO">
        <id property="boardId" column="BOARD_ID"/>
        <result property="title" column="TITLE"/>
        <result property="content" column="CONTENT"/>
        <result property="regUserId" column="REG_USER_ID"/>
        <result property="regDate" column="REG_DATE"/>
        <result property="updDate" column="UPD_DATE"/>
    </resultMap>

    <select id="selectBoardList" parameterType="boardVO" resultMap="boardResultMap">
        SELECT B.BOARD_ID, B.TITLE, B.CONTENT,
               B.REG_USER_ID, U.USER_NM AS REG_USER_NM,
               B.REG_DATE, B.UPD_DATE
        FROM   TB_BOARD B
               INNER JOIN TB_USER U ON B.REG_USER_ID = U.USER_ID
        <where>
            <if test="title != null and title != ''">
                AND B.TITLE LIKE '%' || #{title} || '%'
            </if>
        </where>
        ORDER BY B.REG_DATE DESC
    </select>
</mapper>
```

---

## 참고

- eGovFrame Implementation Tool: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3
- eGovFrame 개발환경 다운로드: https://www.egovframe.go.kr/eng/ntt/nttRead.do?bbsId=101&menuNo=21&nttId=1871

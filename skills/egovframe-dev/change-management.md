# 변경관리 (Change Management)

## 개요

**Change Management**는 프로젝트(또는 복수의 프로젝트)에서 개발자 간의 커뮤니케이션을 돕고 체계적인 이슈(버그, 요구사항, 태스크 등)를 관리하는 시스템이다.

전자정부 표준프레임워크는 **JTrac** 기반의 변경관리 시스템(`egovframework-dev-isu.war`)을 제공한다.

## 주요 Feature

| Feature | 설명 |
|---------|------|
| **Easy to Install** | 별도 Customizing 없이 WAR 배포만으로 간단 설치 |
| **Eclipse Integration** | Eclipse 형상관리 Plug-in과 연계하여 커밋 시 이슈 연결 가능 |
| **E-Mail Integration** | 이슈 등록/상태 변경 시 담당자에게 이메일 자동 발송 |
| **Cross Referencing** | 등록된 이슈 간 상호 참조 및 연관 이슈 통합 |
| **Custom Fields/Status** | 스페이스별 필드와 이슈 상태를 사용자 정의 가능 |
| **Detailed History View** | 이슈의 등록자, 담당자, 상태, 변경이력 조회 |
| **Statistics** | 스페이스별/사용자별 통계로 전체 현황 파악 |
| **Search** | 다양한 검색 조건(삭제된 이슈 포함)으로 빠른 검색 |
| **Dashboard** | 등록/할당된 이슈와 스페이스 현황을 한눈에 파악 |
| **Administration Management** | 사용자관리, 스페이스 관리, 통계 등 강력한 관리 기능 |

## Change Management 프로세스

```
관리자
  │ 스페이스 생성 (프로젝트별)
  │ 필드 정의 (우선순위, 심각도 등)
  │ 상태 정의 (NEW → OPEN → ASSIGNED → SOLVED → CLOSED)
  │ 롤 정의 (PM, ARCHITECT, DEVELOPER 등)
  │ 사용자 등록 및 롤 할당
  ▼
사용자
  │ 이슈 등록 (버그, 요구사항, 태스크)
  │ 담당자 할당 → E-Mail 알림 발송
  │ 상태 변경 (OPEN → ASSIGNED → SOLVED)
  │ 관련 이슈 참조 연결
  │ 코멘트 작성
  ▼
관리자
  │ 통계 확인 (스페이스별 / 사용자별)
  │ 전체 이슈 현황 대시보드 조회
```

## 설치

### 사전 요구사항

| 항목 | 요건 |
|------|------|
| JDK | 5.x 이상 (현재 환경: JDK 17 권장) |
| WAS | Tomcat 8.5 이상 |
| DBMS | MySQL, Oracle, Altibase, Tibero 지원 |

### WAR 파일 배포

```bash
# 1. WAR 파일 다운로드
# URL: https://www.egovframe.go.kr/ → 다운로드 > 개발환경
# 파일명: egovframework-dev-isu.war

# 2. Tomcat webapps에 배포
cp egovframework-dev-isu.war $TOMCAT_HOME/webapps/

# 3. Tomcat 재시작
$TOMCAT_HOME/bin/startup.sh

# 4. 접속 확인
# http://domain:port/egovframework-dev-isu
# 초기 로그인: admin / admin123
```

## 데이터베이스 설정

### DBMS별 설정 파일 경로

```
egovframework-dev-isu/
└── WEB-INF/
    ├── config/spring/
    │   ├── context-hibernate.xml   ← Hibernate 방언(dialect) 설정
    │   └── context-datasource.xml  ← DB 연결 정보 설정
    └── classes/hibernate/
        └── jtrac.hbm.xml           ← Hibernate 매핑 파일
```

### MySQL 설정

**context-hibernate.xml**
```xml
<prop key="hibernate.dialect">org.hibernate.dialect.MySQLDialect</prop>
```

**context-datasource.xml**
```xml
<property name="driverClassName" value="com.mysql.jdbc.Driver"/>
<property name="url" value="jdbc:mysql://192.168.1.100:3306/issuedb"/>
<property name="username" value="issueuser"/>
<property name="password" value="password"/>
```

>  MySQL은 기본값으로 설정되어 있어 context-hibernate.xml, context-datasource.xml 수정 생략 가능

### Oracle 설정

**context-hibernate.xml**
```xml
<prop key="hibernate.dialect">org.hibernate.dialect.Oracle9Dialect</prop>
```

**context-datasource.xml**
```xml
<property name="driverClassName" value="oracle.jdbc.OracleDriver"/>
<property name="url" value="jdbc:oracle:thin:@192.168.1.100:1521:ORCL"/>
<property name="username" value="issueuser"/>
<property name="password" value="password"/>
```

### Altibase 설정

```xml
<!-- context-hibernate.xml -->
<prop key="hibernate.dialect">org.hibernate.dialect.AltibaseDialect</prop>

<!-- context-datasource.xml -->
<property name="driverClassName" value="Altibase.jdbc.driver.AltibaseDriver"/>
<property name="url" value="jdbc:Altibase://192.168.1.100:1721/issuedb"/>
```

### Tibero 설정

```xml
<!-- context-hibernate.xml -->
<prop key="hibernate.dialect">org.hibernate.dialect.Oracle9Dialect</prop>

<!-- context-datasource.xml -->
<property name="driverClassName" value="com.tmax.tibero.jdbc.TbDriver"/>
<property name="url" value="jdbc:tibero:thin:@192.168.1.100:1821:issuedb"/>
```

### 테이블 생성 스크립트

| DBMS | 스크립트 |
|------|---------|
| MySQL | issue_mysql.script |
| Oracle | issue_oracle.script |
| Altibase | issue_altibase.script |
| Tibero | issue_tibero.script |

```bash
# Oracle 예시
sqlplus issueuser/password@ORCL @issue_oracle.script
```

### Lucene 검색 인덱스 설정

**1. 인덱스 디렉토리 생성**
```bash
mkdir -p /opt/issue/indexes
```

**2. context-lucene.xml 수정**
```xml
<!-- 경로: WEB-INF/config/spring/context-lucene.xml -->
<bean id="indexDirectory"
      class="org.springmodules.lucene.index.support.FSDirectoryFactoryBean">
    <!-- 절대 경로로 변경 -->
    <property name="location" value="file:///opt/issue/indexes"/>
</bean>
```

## 환경설정 (배포 후)

배포 완료 후 관리자 계정으로 로그인하여 추가 설정:

### 메일 설정

```
메뉴: 설정관리 → 메일 설정
설정 항목:
  - Mail Host: smtp.company.com
  - Port: 587 (TLS) / 465 (SSL)
  - Username: notification@company.com
  - Password: ****
  - From Address: issue-system@company.com
```

### SMS 설정 (선택)

```
메뉴: 설정관리 → SMS 설정
설정 항목:
  - SMS Gateway Host
  - API Key
  - Sender Number
```

>  메일/SMS 설정 없이 사용할 경우, 해당 기능에서 오류가 발생할 수 있다.

### 환경 설정

```
메뉴: 설정관리 → 환경 설정
설정 항목:
  - 파일 업로드 경로: /opt/issue/uploads
  - 인덱스 경로: /opt/issue/indexes (Lucene 설정과 일치)
```

## 관리자 기능

### 스페이스 관리

```
메뉴: 스페이스관리 → 스페이스관리
기능:
  - 스페이스 생성 (프로젝트 단위 이슈 관리 공간)
  - 스페이스별 필드 정의
  - 스페이스별 상태 정의
  - 스페이스 사용자 및 롤 할당
```

### 필드 관리

스페이스에 사용자 정의 필드를 추가하여 이슈를 세분화한다.

| 필드 타입 | 설명 | 예시 |
|----------|------|------|
| Priority (Drop Down) | 우선순위 선택 | Critical / High / Medium / Low |
| Severity (Drop Down) | 심각도 선택 | Blocker / Major / Minor / Trivial |
| Drop Down List | 사용자 정의 목록 | 모듈명, 담당팀 등 |
| Decimal Number | 숫자 입력 | 예상 작업 시간 (시간) |
| Free Text Field | 자유 텍스트 입력 | 추가 설명 |
| Date Field | 날짜 선택 | 완료 예정일 |

### 상태 관리

이슈 생명주기를 정의한다.

```
기본 상태: NEW → OPEN → CLOSED

권장 커스텀 상태 추가:
NEW → OPEN → ASSIGNED → IN_PROGRESS → SOLVED → VERIFIED → CLOSED
                                              ↘ REJECTED
```

### 롤 관리

```
기본 롤:
  - DEFAULT: 스페이스 생성 시 기본 롤
  - ROLE_ADMIN: 관리자 롤

커스텀 롤 예시:
  - PROJECT_MANAGER: 이슈 관리 전권
  - ARCHITECT: 기술 검토 및 이슈 검증
  - DEVELOPER: 이슈 작업 및 상태 변경
  - TESTER: 이슈 등록 및 검증
```

## 관리자/사용자 기능 메뉴 구조

### 관리자 메뉴

| 메뉴(1Level) | 메뉴(2Level) | 설명 |
|-------------|-------------|------|
| 대시보드 | | 등록 스페이스, 등록 이슈, 할당 이슈 한눈에 파악 |
| 개인정보수정 | | ID/이름 제외 개인정보 수정 |
| 스페이스관리 | 스페이스관리 | 스페이스별 이슈 관리 공간 설정 |
| | 필드관리 | 스페이스별 사용자 정의 필드 |
| | 롤관리 | 사용자 권한(롤) 관리 |
| | 상태관리 | 스페이스별 이슈 상태 관리 |
| 사용자관리 | | 사용자 정보 및 스페이스별 롤 관리 |
| 이슈관리 | | 스페이스별 이슈·이력 관리, 관련 이슈 참조, 메일 발송 |
| 이슈검색 | | 다양한 검색 조건(삭제 이슈 포함) |
| 검색인덱싱 | | Lucene 인덱스 재생성 |
| 통계 | 스페이스별 통계 | 스페이스별 이슈 진행현황 |
| | 사용자별 통계 | 사용자별 이슈 진행현황 |
| 설정관리 | 메일 설정 | SMTP 서버 설정 |
| | SMS 설정 | SMS 게이트웨이 설정 |
| | 환경 설정 | 파일 업로드/인덱스 경로 설정 |

### 사용자 메뉴

| 메뉴 | 설명 |
|------|------|
| 대시보드 | 내 스페이스, 내가 등록한 이슈, 내게 할당된 이슈 |
| 개인정보수정 | ID/이름 제외 개인정보 수정 |
| 이슈관리 | 스페이스별 이슈 등록·수정·이력 관리 |
| 이슈검색 | 다양한 검색 조건으로 이슈 검색 |

## 이슈 등록 워크플로우

```
1. 이슈 등록
   - 스페이스 선택
   - 제목, 내용, 우선순위, 담당자 입력
   - 사용자 정의 필드 입력 (모듈, 심각도 등)
   - 첨부 파일 업로드

2. 할당
   - 담당자 지정 → E-Mail/SMS 알림 자동 발송
   - 상태: NEW → ASSIGNED

3. 처리
   - 담당자가 이슈 작업
   - 상태: ASSIGNED → IN_PROGRESS
   - 코멘트로 진행상황 업데이트

4. 해결
   - 작업 완료 후 상태 변경: IN_PROGRESS → SOLVED
   - 해결 방법 코멘트 작성

5. 검증 (선택)
   - 테스터가 해결 확인
   - 상태: SOLVED → VERIFIED → CLOSED
   - 또는 재오픈: SOLVED → OPEN

6. 관련 이슈 연결
   - Cross Reference를 통해 연관 이슈 참조
   - 부모/자식 이슈 관계 설정 가능
```

## 통계 및 대시보드

### 스페이스별 통계 확인

```
메뉴: 통계 → 스페이스별 통계
확인 가능:
  - 전체 이슈 수
  - 상태별 이슈 수 (신규/처리중/완료 등)
  - 기간별 이슈 등록 추이
  - 담당자별 이슈 분포
```

### 사용자별 통계 확인

```
메뉴: 통계 → 사용자별 통계
확인 가능:
  - 사용자별 등록 이슈 수
  - 사용자별 할당 이슈 수
  - 사용자별 완료 이슈 수
```

## Eclipse 통합 (이슈-커밋 연계)

```
Eclipse SVN Commit 시 이슈 연계:
1. 파일 우클릭 → Team → Commit
2. 커밋 메시지에 이슈 번호 입력:
   "fix: 로그인 오류 수정 [#123]"
   또는 "[관련이슈:#123] 로그인 모듈 수정"
3. Change Management에서 해당 이슈 조회 시 커밋 이력 확인 가능
```

## Common Mistakes

| 실수 | 해결 |
|------|------|
| WAR 배포 후 접속 불가 | context-datasource.xml DB 연결 정보 확인 |
| 이슈 검색 결과 없음 | 검색인덱싱 메뉴에서 인덱스 재생성 |
| E-Mail 발송 오류 | 설정관리 → 메일 설정에서 SMTP 정보 확인 |
| 파일 첨부 실패 | 설정관리 → 환경설정에서 업로드 경로 확인 (쓰기 권한 필요) |
| Oracle에서 오류 | jtrac.hbm.xml Oracle 버전으로 교체 필요 |
| 로그인 불가 (초기) | 기본 계정: admin / admin123 확인 |
| 한글 깨짐 | Tomcat connector URIEncoding="UTF-8" 설정 추가 |

## References

- 변경관리 공식 문서: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev2:isu:change_management
- JTrac 프로젝트: https://jtrac.info/
- eGovFrame 개발환경 다운로드: https://www.egovframe.go.kr/home/sub.do?menuNo=94

# 코드 검사 (SpotBugs) 가이드 (eGovFrame 4.3)

## 개요

eGovFrame IDE는 **SpotBugs** (+ FindSecurityBugs 플러그인)를 통해 정적 소스 코드 분석을 지원한다.  
행정안전부 49개 보안약점 항목을 포함하여 141개 이상의 취약성 유형을 자동으로 검출한다.

---

## 1. SpotBugs + FindSecurityBugs 개요

| 항목 | 내용 |
|------|------|
| **SpotBugs** | Java 정적 분석 도구 (구 FindBugs) |
| **FindSecurityBugs** | SpotBugs의 보안 전용 플러그인 (Philippe Arteau 제작) |
| **최신 버전** | SpotBugs 4.8.5 (2024년 5월 배포) |
| **탐지 능력** | 823개+ 고유 API 시그니처, 141개 취약성 유형 |
| **지원 프레임워크** | Spring-MVC, Struts, Tapestry 등 |
| **CI/CD 통합** | Jenkins, SonarQube 지원 |
| **표준 준수** | OWASP TOP 10, CWE 커버 |

---

## 2. 설치 방법

### Eclipse SpotBugs 플러그인 설치

1. **Eclipse Marketplace** 열기: `Help > Eclipse Marketplace`
2. `SpotBugs` 검색
3. **SpotBugs Eclipse plugin** 설치

### FindSecurityBugs 플러그인 추가

1. FindSecurityBugs 플러그인 다운로드:  
   https://find-sec-bugs.github.io/ → JAR 파일 다운로드

2. Eclipse 설정 열기:  
   `Window > Preferences > Java > SpotBugs > Plugins and misc settings`

3. **Add** 버튼 클릭 → 다운로드한 JAR 파일 선택 → **OK**

---

## 3. Eclipse에서 SpotBugs 실행

### 프로젝트 분석 실행

```
프로젝트 우클릭 > SpotBugs > Find Bugs
```

### 결과 확인

1. `Window > Show View > Other > SpotBugs > Bug Explorer` 열기
2. **SpotBugs Perspective**에서 탐지된 버그 목록 확인
3. 각 항목을 **더블클릭**하면 해당 소스 라인으로 이동

### 결과 읽는 법

| 심각도 | 아이콘 | 의미 |
|--------|--------|------|
| Blocker |  | 즉시 수정 필요 |
| Critical |  | 높은 우선순위 |
| Major |  | 중간 우선순위 |
| Minor |  | 낮은 우선순위 |

---

## 4. 행정안전부 49개 보안약점 주요 탐지 룰

| 보안 항목 | 관련 Detector | 설명 |
|---------|-------------|------|
| **SQL 삽입** | `SqlInjectionDetector` `AndroidSqlInjectionDetector` | SQL문 입력값이 고정값이 아니거나 PreparedStatement 미사용 검사 |
| **경로 조작 및 자원 삽입** | `PathTraversalDetector` | File, FileWriter 등에 외부 입력값 사용 시 검사 |
| **크로스사이트 스크립트(XSS)** | `XssServletDetector` `XssMvcApiDetector` `XssTwirlDetector` `XssJspDetector` | 신뢰할 수 없는 소스의 입력값 사용 전 검증 여부 확인 |
| **운영체제 명령어 삽입** | `CommandInjectionDetector` | 환경 변수를 통한 OS 명령어 실행 검사 |
| **위험한 형식 파일 업로드** | `FileUploadDetector` | 파일 업로드 시 확장자 검증 누락 검사 |
| **신뢰할 수 없는 URL 주소로 자동 접속 연결** | `UnvalidatedRedirectDetector` | 검증 없는 URL 리다이렉트 검사 |
| **CSRF** | `SpringCsrfProtectionDisabledDetector` | Spring Security CSRF 방어 비활성화 검사 |
| **하드코드된 비밀번호** | `ConstantPasswordDetector` | 소스 코드에 고정 비밀번호 포함 검사 |
| **취약한 암호화 알고리즘** | `DesUsageDetector` `TDesUsageDetector` | DES, 3DES 등 취약 암호화 알고리즘 사용 검사 |
| **중요 정보 평문 저장** | `UnencryptedSocketDetector` | 암호화 미사용 소켓 통신 검사 |
| **부적절한 예외처리** | `FindReturnRef` | 예외를 무시하거나 빈 catch 블록 검사 |
| **LDAP 삽입** | `LdapInjectionDetector` | LDAP 쿼리의 외부 입력값 검증 누락 |
| **XML 삽입** | `XmlInjectionDetector` | XML 구조에 외부 입력값 삽입 검사 |
| **HTTP 응답 분할** | `ResponseSplittingDetector` | HTTP 헤더에 CRLF 삽입 검사 |

---

## 5. 주요 보안약점 수정 예시

### SQL 삽입 수정

```java
// ❌ 취약 코드 (String concatenation)
String query = "SELECT * FROM users WHERE id = '" + userId + "'";
Statement stmt = conn.createStatement();
ResultSet rs = stmt.executeQuery(query);

// ✅ 안전 코드 (PreparedStatement)
String query = "SELECT * FROM users WHERE id = ?";
PreparedStatement pstmt = conn.prepareStatement(query);
pstmt.setString(1, userId);
ResultSet rs = pstmt.executeQuery();
```

### XSS 수정

```java
// ❌ 취약 코드 (출력 시 인코딩 없음)
response.getWriter().println("<p>" + userInput + "</p>");

// ✅ 안전 코드 (HTML 인코딩)
import org.springframework.web.util.HtmlUtils;
response.getWriter().println("<p>" + HtmlUtils.htmlEscape(userInput) + "</p>");
```

```jsp
<%-- ❌ 취약 JSP --%>
<p>${param.input}</p>

<%-- ✅ 안전 JSP (JSTL out 태그 사용) --%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<p><c:out value="${param.input}"/></p>
```

### 하드코드된 비밀번호 수정

```java
// ❌ 취약 코드
String password = "admin1234";

// ✅ 안전 코드 (외부 설정에서 주입)
@Value("${db.password}")
private String password;
```

### 경로 조작 수정

```java
// ❌ 취약 코드
String filePath = uploadDir + "/" + fileName;  // 경로 조작 가능
File file = new File(filePath);

// ✅ 안전 코드 (파일명 검증 + 정규화)
String sanitized = fileName.replaceAll("[^a-zA-Z0-9._-]", "_");
String filePath = uploadDir + File.separator + sanitized;
File file = new File(filePath).getCanonicalFile();

// 허용된 디렉토리 밖으로 벗어나는지 확인
if (!file.getPath().startsWith(new File(uploadDir).getCanonicalPath())) {
    throw new SecurityException("Invalid file path");
}
```

---

## 6. Maven SpotBugs 플러그인 설정 (CI/CD 연동)

```xml
<build>
    <plugins>
        <plugin>
            <groupId>com.github.spotbugs</groupId>
            <artifactId>spotbugs-maven-plugin</artifactId>
            <version>4.8.2.0</version>
            <configuration>
                <!-- 최소 심각도 설정 -->
                <threshold>Medium</threshold>
                <!-- 노력 수준: min, default, max -->
                <effort>Max</effort>
                <!-- FindSecurityBugs 플러그인 통합 -->
                <plugins>
                    <plugin>
                        <groupId>com.h3xstream.findsecbugs</groupId>
                        <artifactId>findsecbugs-plugin</artifactId>
                        <version>1.12.0</version>
                    </plugin>
                </plugins>
                <!-- 특정 버그 카테고리만 포함 -->
                <includeFilterFile>spotbugs-security-include.xml</includeFilterFile>
                <!-- 특정 항목 제외 -->
                <excludeFilterFile>spotbugs-exclude.xml</excludeFilterFile>
                <!-- 빌드 실패 조건 -->
                <failOnError>true</failOnError>
            </configuration>
            <executions>
                <!-- verify 단계에서 자동 실행 -->
                <execution>
                    <goals>
                        <goal>check</goal>
                    </goals>
                </execution>
            </executions>
        </plugin>
    </plugins>
</build>

<reporting>
    <plugins>
        <plugin>
            <groupId>com.github.spotbugs</groupId>
            <artifactId>spotbugs-maven-plugin</artifactId>
            <version>4.8.2.0</version>
        </plugin>
    </plugins>
</reporting>
```

### 포함 필터 (spotbugs-security-include.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<FindBugsFilter>
    <!-- 보안 관련 버그 카테고리만 포함 -->
    <Match>
        <Bug category="SECURITY"/>
    </Match>
    <Match>
        <Bug category="CORRECTNESS"/>
    </Match>
</FindBugsFilter>
```

### 제외 필터 (spotbugs-exclude.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<FindBugsFilter>
    <!-- 특정 클래스 제외 (생성된 코드 등) -->
    <Match>
        <Class name="~.*\$.*"/>
    </Match>
    <!-- 특정 버그 유형 제외 -->
    <Match>
        <Bug pattern="EI_EXPOSE_REP"/>
    </Match>
</FindBugsFilter>
```

---

## 7. Maven 명령어

```bash
# SpotBugs 분석 실행
mvn spotbugs:check

# HTML 보고서 생성
mvn spotbugs:spotbugs
mvn site -DgenerateReports=false
# → target/site/spotbugs.html

# GUI로 결과 확인
mvn spotbugs:gui
```

---

## 8. 보안약점 vs eGovFrame 예제 포함 여부

| 보안 항목 | eGovFrame 예제 포함 |
|---------|:-------------------:|
| SQL 삽입 |  |
| 크로스사이트 스크립트 |  |
| 경로 조작 |  |
| 운영체제 명령어 삽입 |  |
| CSRF |  |
| 하드코드된 비밀번호 |  |
| 취약한 암호화 알고리즘 |  |
| 위험한 형식 파일 업로드 |  |
| 부적절한 예외처리 |  |
| LDAP 삽입 | - |

---

## 9. 자주 발생하는 False Positive 처리

```java
// SpotBugs 경고 억제 (꼭 필요한 경우에만 사용)
@SuppressFBWarnings(
    value = "SQL_INJECTION_SPRING_JDBC",
    justification = "이 쿼리는 내부 시스템 관리용으로 외부 입력이 없음"
)
public List<Map<String, Object>> executeAdminQuery(String sql) {
    return jdbcTemplate.queryForList(sql);
}
```

---

## 참고

- SpotBugs 공식 가이드 (eGovFrame): https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3:tst:spotbugs
- FindSecurityBugs 공식 사이트: https://find-sec-bugs.github.io/
- SpotBugs GitHub: https://github.com/spotbugs/spotbugs
- SpotBugs Maven Plugin: https://spotbugs.readthedocs.io/en/latest/maven.html
- 행정안전부 SW 보안약점: https://www.kisa.or.kr/

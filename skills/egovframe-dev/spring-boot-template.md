# Spring Boot 템플릿 프로젝트 가이드 (eGovFrame 4.3)

## 개요

eGovFrame 기반의 Spring Boot 애플리케이션 개발을 위한 Boot Template Project 생성 마법사를 제공한다.  
기본적인 코드(Controller, Service, DAO, Mapper, View 등)를 포함한 프로젝트를 자동 생성하여 개발 편의성을 제공한다.

## 제공 템플릿

| 템플릿 유형 | 설명 |
|------------|------|
| **Simple Homepage** | 단순 홈페이지 기능 구현에 필요한 경량화된 실행환경 제공 |

### Simple Homepage 제공 기능
- 메인 페이지
- 사용자 관리
- 공지사항 관리
- 게시판 관리
- 안내 관리

---

## 1. Boot Template Project 생성 방법

### 마법사 실행

**방법 1 (메뉴)**
```
File > New > eGovFrame Boot Template Project
(eGovFrame Perspective 내에서)
```

**방법 2 (단축키)**
```
Ctrl+N → eGovFrame > eGovFrame Boot Template Project → Next
```

### 생성 단계

**Step 1**: 템플릿 유형 선택
- Simple Homepage 선택 → **Next**

**Step 2**: 프로젝트 설정 입력

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| Project Name | 새 프로젝트 이름 | (공백) |
| Use default Workspace location | 체크 시 기본 작업공간에 생성 | Checked |
| Target Runtime | 웹 애플리케이션을 실행할 서버 선택 | - |
| Dynamic Web Module Version | 동적 웹 모듈 버전 | 3.1 |

**Step 3**: Maven 설정 (Group Id, Artifact Id, Version 등)

**Step 4**: **Finish** 클릭 → 프로젝트 생성

---

## 2. 생성된 프로젝트 구조

```
{project-name}/
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── egovframework/
│   │   │       └── example/
│   │   │           ├── EgovBootApplication.java       # Spring Boot 진입점
│   │   │           ├── cmmn/                          # 공통 모듈
│   │   │           │   ├── EgovWebSecurityConfig.java
│   │   │           │   └── EgovCommonMapper.xml
│   │   │           ├── board/                         # 게시판
│   │   │           │   ├── web/BoardController.java
│   │   │           │   ├── service/BoardService.java
│   │   │           │   ├── service/BoardServiceImpl.java
│   │   │           │   ├── service/BoardVO.java
│   │   │           │   └── mapper/BoardMapper.java
│   │   │           ├── user/                          # 사용자 관리
│   │   │           └── notice/                        # 공지사항
│   │   ├── resources/
│   │   │   ├── application.properties                 # Spring Boot 설정
│   │   │   ├── application-local.properties
│   │   │   ├── mapper/                                # MyBatis Mapper XML
│   │   │   │   └── BoardMapper.xml
│   │   │   └── egovframework/
│   │   │       └── spring/
│   │   │           └── context-*.xml
│   │   └── webapp/
│   │       ├── WEB-INF/
│   │       │   └── jsp/                               # JSP 뷰
│   │       └── static/                                # 정적 리소스
│   └── test/
│       └── java/
├── pom.xml
└── README.md
```

---

## 3. pom.xml 핵심 구성

```xml
<parent>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-parent</artifactId>
    <version>2.7.18</version>
    <relativePath/>
</parent>

<properties>
    <java.version>17</java.version>
    <egovframework.version>4.3.0</egovframework.version>
</properties>

<dependencies>
    <!-- eGovFrame Boot Starter -->
    <dependency>
        <groupId>egovframework.rte</groupId>
        <artifactId>egovframework.rte.ptl.mvc</artifactId>
        <version>${egovframework.version}</version>
    </dependency>

    <!-- Spring Boot Web -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-web</artifactId>
    </dependency>

    <!-- Spring Boot Security -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-security</artifactId>
    </dependency>

    <!-- MyBatis Spring Boot -->
    <dependency>
        <groupId>org.mybatis.spring.boot</groupId>
        <artifactId>mybatis-spring-boot-starter</artifactId>
        <version>2.3.1</version>
    </dependency>

    <!-- JSP 지원 -->
    <dependency>
        <groupId>org.apache.tomcat.embed</groupId>
        <artifactId>tomcat-embed-jasper</artifactId>
    </dependency>
    <dependency>
        <groupId>jakarta.servlet.jsp.jstl</groupId>
        <artifactId>jakarta.servlet.jsp.jstl-api</artifactId>
    </dependency>

    <!-- 내장 H2 (개발용) -->
    <dependency>
        <groupId>com.h2database</groupId>
        <artifactId>h2</artifactId>
        <scope>runtime</scope>
    </dependency>

    <!-- Test -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-test</artifactId>
        <scope>test</scope>
    </dependency>
</dependencies>

<build>
    <plugins>
        <plugin>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-maven-plugin</artifactId>
        </plugin>
    </plugins>
</build>
```

---

## 4. application.properties 설정

```properties
# 서버 포트
server.port=8080

# JSP 뷰 설정
spring.mvc.view.prefix=/WEB-INF/jsp/
spring.mvc.view.suffix=.jsp

# 데이터소스 (로컬 개발 - H2)
spring.datasource.url=jdbc:h2:mem:egovdb;DB_CLOSE_DELAY=-1;MODE=MySQL
spring.datasource.driver-class-name=org.h2.Driver
spring.datasource.username=sa
spring.datasource.password=

# H2 콘솔 (개발용)
spring.h2.console.enabled=true
spring.h2.console.path=/h2-console

# MyBatis
mybatis.mapper-locations=classpath*:mapper/**/*Mapper.xml
mybatis.type-aliases-package=egovframework.example
mybatis.configuration.map-underscore-to-camel-case=true

# 로깅
logging.level.egovframework=DEBUG
logging.level.org.springframework=INFO
```

`application-prod.properties` (운영):

```properties
# 운영 DB (MySQL 예시)
spring.datasource.url=jdbc:mysql://localhost:3306/egovdb?useUnicode=true&characterEncoding=UTF-8
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver
spring.datasource.username=${DB_USER}
spring.datasource.password=${DB_PASS}

# H2 콘솔 비활성화
spring.h2.console.enabled=false
```

---

## 5. Spring Boot 진입점 (EgovBootApplication.java)

```java
package egovframework.example;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.web.servlet.support.SpringBootServletInitializer;

@SpringBootApplication
public class EgovBootApplication extends SpringBootServletInitializer {

    @Override
    protected SpringApplicationBuilder configure(SpringApplicationBuilder application) {
        // WAR 배포를 위한 설정 (외부 WAS 사용 시)
        return application.sources(EgovBootApplication.class);
    }

    public static void main(String[] args) {
        SpringApplication.run(EgovBootApplication.class, args);
    }
}
```

---

## 6. MyBatis Mapper 인터페이스 방식 (Boot 권장)

Boot 템플릿은 XML DAO 대신 **Mapper 인터페이스** 방식을 주로 사용한다:

```java
package egovframework.example.board.mapper;

import java.util.List;
import org.apache.ibatis.annotations.Mapper;
import egovframework.example.board.service.BoardVO;

@Mapper
public interface BoardMapper {
    List<BoardVO> selectBoardList(BoardVO vo);
    BoardVO selectBoard(Long id);
    int insertBoard(BoardVO vo);
    int updateBoard(BoardVO vo);
    int deleteBoard(Long id);
}
```

---

## 7. 실행 방법

### 개발 환경 (내장 Tomcat)

```bash
# Maven으로 실행
mvn spring-boot:run

# 프로파일 지정
mvn spring-boot:run -Dspring.profiles.active=local
```

### JAR 빌드 및 실행

```bash
# 빌드
mvn clean package

# 실행
java -jar target/{project-name}-1.0.0-SNAPSHOT.jar

# 프로파일 지정
java -jar target/*.jar --spring.profiles.active=prod
```

### 접속 확인

| URL | 설명 |
|-----|------|
| `http://localhost:8080` | 메인 페이지 |
| `http://localhost:8080/h2-console` | H2 콘솔 (개발용) |
| `http://localhost:8080/board/list` | 게시판 목록 |

---

## 8. 전통적 eGovFrame vs Boot Template 비교

| 구분 | 전통적 eGovFrame | Boot Template |
|------|-----------------|---------------|
| WAS | 외부 Tomcat 필요 | 내장 Tomcat |
| 설정 | XML 중심 | Properties/YAML 중심 |
| DAO | EgovAbstractDAO 상속 | @Mapper 인터페이스 |
| 빌드 | WAR | JAR (또는 WAR 선택) |
| 기동 | WAS 배포 | java -jar |
| 자동 설정 | 없음 | Spring Boot AutoConfigure |

---

## 참고

- Boot Template 공식 가이드: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.0:imp:editor:create_boot_template_project_wizard
- eGovFrame Boot GitHub: https://github.com/eGovFramework/egovframe-template-simple-backend
- eGovFrame Boot React Frontend: https://github.com/eGovFramework/egovframe-template-simple-react

---
name: egovframe-dev
description: "전자정부 표준프레임워크(eGovFrame) 4.3 기반 Java 웹 개발 가이드: Maven 프로젝트 초기화, Spring MVC(Controller/Service/DAO) 패턴, MyBatis 데이터 접근, Spring Test 기반 JUnit 테스트, SpotBugs 보안 분석, Maven/Gradle 빌드 설정. eGovFrame, 전자정부프레임워크, 공공 SI 프로젝트를 개발하거나 관련 코드·설정을 작성할 때 사용한다."
---

# eGovFrame Development

## Contents

- Overview / When to Use — 개요와 사용 시점
- Environment Requirements / Project Structure — 환경 설정과 프로젝트 구조
- Quick Reference / Sub Guides — 빠른 참조와 세부 가이드 목록
- Core Patterns — Controller, Service, DAO, MyBatis 등 핵심 패턴
- Security Analysis (SpotBugs) — 보안 분석 설정
- Build Configuration — Maven/Gradle 빌드 설정
- Common Mistakes / Best Practices / References — 자주 하는 실수, 모범 사례, 참고 자료
- Sub guides — 같은 디렉터리의 주제별 .md (project-setup, code-generation, mybatis-mapper, unit-testing, gradle-build, docker-deployment, msa-template, spring-boot-template 등)

## Overview

한 줄 요약: 전자정부 표준프레임워크 4.3 기반 Java 웹 애플리케이션 개발을 위한 종합 가이드

eGovFrame은 대한민국 행정안전부가 제공하는 공공 정보 시스템 개발 표준 프레임워크이다. Spring MVC + MyBatis 조합을 기반으로 하며, 계층 구조(Controller → Service → DAO)와 XML 설정 중심의 패턴을 따른다.

## When to Use

- eGovFrame 프로젝트 생성 시
- Spring 기반 MVC 개발 시 (Controller, Service, DAO 패턴)
- MyBatis Mapper 작성 시
- JUnit 단위테스트 작성 시
- Maven/Gradle 빌드 설정 시
- SpotBugs 보안 분석 시

## Environment Requirements (환경 설정)

| 구분 | 권장 버전 | 비고 |
|------|----------|------|
| JDK | 17 이상 | Mac: 21 이상 (Eclipse 2024-09) |
| Eclipse | 4.31.0 (2024-03) | Enterprise Java and Web Developers |
| WAS | Apache Tomcat 8.5.x 이상 | |
| Spring | 5.3.37 | |
| Servlet | 3.1 이상 | |

## Project Structure (프로젝트 구조)

```
src/
├── main/
│   ├── java/
│   │   └── egov/
│   │       └── {project}/
│   │           ├── cmmn/        # 공통
│   │           ├── cont/        # Controller
│   │           ├── service/     # Service
│   │           ├── dao/         # DAO
│   │           └── vo/          # VO/DTO
│   └── resources/
│       ├── mapper/             # MyBatis Mapper
│       └── egovframework/      # 설정 파일
└── test/
    └── java/                   # 테스트 소스
```

## Quick Reference

### 어노테이션/MVC 패턴

| 영역 | 주요 어노테이션/클래스 |
|------|----------------------|
| Controller | @Controller, @RequestMapping, @GetMapping, @PostMapping, @RequestParam, Model |
| Service | @Service, @Transactional, @Autowired, @Required |
| DAO | @Repository, @Autowired |
| VO | @Getter/@Setter (Lombok), toString(), Serializable |
| Exception | @ExceptionHandler, @ControllerAdvice |

### MyBatis 태그

| 태그 | 용도 |
|------|------|
| `<select>` | SELECT 쿼리 |
| `<insert>` | INSERT 쿼리 |
| `<update>` | UPDATE 쿼리 |
| `<delete>` | DELETE 쿼리 |
| `<if>` | 조건문 |
| `<where>` | WHERE 조건 자동 생성 |
| `<foreach>` | 반복문 (IN 절 등) |
| `<choose>` | if-else 문 |

### Maven Lifecycle

| 명령어 | 설명 |
|--------|------|
| `mvn clean` | 빌드 디렉토리 정리 |
| `mvn compile` | 컴파일 |
| `mvn test` | 단위테스트 실행 |
| `mvn package` | WAR/JAR 파일 생성 |
| `mvn install` | 로컬 저장소에 설치 |
| `mvn deploy` | 원격 저장소에 배포 |

### 의존성 Scope

| Scope | 설명 |
|-------|------|
| compile | 기본값, 모든 클래스패스에서 사용 가능 |
| provided | 컴파일 시 사용, 패키지에 포함 안됨 (WAS 제공) |
| runtime | 런타임 시에만 사용 (JDBC 드라이버) |
| test | 테스트 시에만 사용 (JUnit) |

## Sub Guides (상세 가이드)

더 자세한 내용은 각 상세 가이드를 참고하세요.

| 가이드 | 설명 |
|--------|------|
| [project-setup.md](project-setup.md) | 프로젝트 생성, Maven 설정, 디렉토리 구조, web.xml, dispatcher-servlet.xml |
| [unit-testing.md](unit-testing.md) | JUnit 4, Mockito Mock, Spring MVC Test, REST API Test |
| [mybatis-mapper.md](mybatis-mapper.md) | MyBatis 매퍼 XML, 동적 SQL, JOIN, 페이지네이션 |
| [gradle-build.md](gradle-build.md) | Gradle Wrapper, build.gradle 설정, 의존성 구성, 멀티 프로젝트, Eclipse 통합 |
| [docker-deployment.md](docker-deployment.md) | Dockerfile 기반 Docker 이미지 제작, Maven docker-maven-plugin, 컨테이너 실행 |
| [spring-boot-template.md](spring-boot-template.md) | Spring Boot 템플릿 프로젝트 생성, Simple Homepage 템플릿, Boot 프로젝트 구조 |
| [msa-template.md](msa-template.md) | MSA 템플릿 프로젝트, 마이크로서비스 아키텍처, 분산 시스템 |
| [mobile-ide.md](mobile-ide.md) | 모바일 애플리케이션 개발, Mobile Template Project, Hybrid App |
| [batch-ide.md](batch-ide.md) | Batch IDE, Batch Template Project, Job/JobLauncher 마법사, Batch 테스트 |
| [uml-editor.md](uml-editor.md) | UML 편집기, Use Case/Class/Sequence/Activity 다이어그램 |
| [erd-editor.md](erd-editor.md) | ERD 편집기, 논리/물리 모델, 데이터베이스 설계 |
| [webflow-editor.md](webflow-editor.md) | Spring WebFlow 편집기, 플로우 정의, 상태 관리 |
| [code-generation.md](code-generation.md) | 템플릿/모델 기반 코드 생성, CRUD 자동화 |
| [code-inspection.md](code-inspection.md) | SpotBugs 보안 분석, 정적 코드 분석, 커버리지 |
| [integration-build.md](integration-build.md) | Jenkins CI/CD 통합빌드, SCM Polling, 빌드 트리거, 테스트 리포트 |
| [nexus-repository.md](nexus-repository.md) | Nexus 저장소 설치/구성, Maven Repository 설정, Artifact 배포 |
| [configuration-management.md](configuration-management.md) | 형상관리 SVN/Git 비교, Subversive Eclipse 플러그인, 체크아웃/커밋/브랜치 전략 |
| [change-management.md](change-management.md) | 이슈 등록/워크플로우, 스페이스 관리, 대시보드/통계 |

## Core Patterns

### 1. Controller Pattern

```java
@Controller
@RequestMapping("/sample/*")
public class SampleController {

    @Autowired
    private SampleService sampleService;

    @RequestMapping(value = "list", method = RequestMethod.GET)
    public String list(Model model) throws Exception {
        model.addAttribute("resultList", sampleService.selectSampleList());
        return "sample/list";
    }

    @RequestMapping(value = "view", method = RequestMethod.GET)
    public String view(@RequestParam("id") String id, Model model) throws Exception {
        model.addAttribute("result", sampleService.selectSample(id));
        return "sample/view";
    }
}
```

### 2. Service Pattern

```java
@Service
@Transactional(rollbackFor = Exception.class)
public class SampleService {

    @Autowired
    private SampleDAO sampleDAO;

    public List<SampleVO> selectSampleList() throws Exception {
        return sampleDAO.selectSampleList();
    }

    public SampleVO selectSample(String id) throws Exception {
        return sampleDAO.selectSample(id);
    }

    @Required
    public void setSampleDAO(SampleDAO sampleDAO) {
        this.sampleDAO = sampleDAO;
    }
}
```

### 3. DAO Pattern

```java
@Repository
public class SampleDAO extends EgovAbstractDAO {

    public List<SampleVO> selectSampleList() {
        return list("sampleDAO.selectSampleList", null);
    }

    public SampleVO selectSample(String id) {
        return (SampleVO) select("sampleDAO.selectSample", id);
    }

    public void insertSample(SampleVO vo) {
        insert("sampleDAO.insertSample", vo);
    }

    public void updateSample(SampleVO vo) {
        update("sampleDAO.updateSample", vo);
    }

    public void deleteSample(String id) {
        delete("sampleDAO.deleteSample", id);
    }
}
```

### 4. MyBatis Mapper Pattern

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE mapper PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN"
"http://mybatis.org/dtd/mybatis-3-mapper.dtd">

<mapper namespace="sampleDAO">

    <resultMap id="sample" type="egovframework.example.sample.service.SampleVO">
        <id property="id" column="ID"/>
        <result property="name" column="NAME"/>
        <result property="description" column="DESCRIPTION"/>
        <result property="regDate" column="REG_DATE"/>
    </resultMap>

    <select id="selectSampleList" parameterType="sampleVO" resultMap="sample">
        SELECT * FROM SAMPLE
        WHERE 1=1
        <if test="searchKeyword != null and searchKeyword != ''">
            AND NAME LIKE '%' || #{searchKeyword} || '%'
        </if>
        ORDER BY REG_DATE DESC
    </select>

    <select id="selectSample" parameterType="String" resultMap="sample">
        SELECT * FROM SAMPLE WHERE ID = #{id}
    </select>

    <insert id="insertSample" parameterType="sampleVO">
        <selectKey keyProperty="id" resultType="String" order="BEFORE">
            SELECT 'SAMPLE_' || SEQ_SAMPLE.NEXTVAL FROM DUAL
        </selectKey>
        INSERT INTO SAMPLE (ID, NAME, DESCRIPTION, REG_DATE)
        VALUES (#{id}, #{name}, #{description}, SYSDATE)
    </insert>

    <update id="updateSample" parameterType="sampleVO">
        UPDATE SAMPLE
        SET NAME = #{name}, DESCRIPTION = #{description}
        WHERE ID = #{id}
    </update>

    <delete id="deleteSample" parameterType="String">
        DELETE FROM SAMPLE WHERE ID = #{id}
    </delete>

</mapper>
```

### 5. VO Pattern

```java
package egovframework.example.sample.service;

import java.io.Serializable;
import lombok.Getter;
import lombok.Setter;
import lombok.ToString;

@Getter
@Setter
@ToString
public class SampleVO implements Serializable {

    private static final long serialVersionUID = 1L;

    private String id;
    private String name;
    private String description;
    private String regDate;
}
```

### 6. Spring Configuration (applicationContext.xml)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xmlns:context="http://www.springframework.org/schema/context"
    xmlns:tx="http://www.springframework.org/schema/tx"
    xsi:schemaLocation="
        http://www.springframework.org/schema/beans
        http://www.springframework.org/schema/beans/spring-beans-4.0.xsd
        http://www.springframework.org/schema/context
        http://www.springframework.org/schema/context/spring-context-4.0.xsd
        http://www.springframework.org/schema/tx
        http://www.springframework.org/schema/tx/spring-tx-4.0.xsd">

    <context:component-scan base-package="egovframework.example"/>
    <context:annotation-config/>

    <!-- DataSource -->
    <bean id="dataSource" class="org.apache.commons.dbcp.BasicDataSource">
        <property name="driverClassName" value="oracle.jdbc.OracleDriver"/>
        <property name="url" value="jdbc:oracle:thin:@localhost:1521:xe"/>
        <property name="username" value="sample"/>
        <property name="password" value="sample"/>
    </bean>

    <!-- SqlSessionFactory -->
    <bean id="sqlSessionFactory" class="org.mybatis.spring.SqlSessionFactoryBean">
        <property name="dataSource" ref="dataSource"/>
        <property name="mapperLocations" value="classpath*:mapper/**/*Mapper.xml"/>
    </bean>

    <!-- SqlSessionTemplate -->
    <bean id="sqlSessionTemplate" class="org.mybatis.spring.SqlSessionTemplate">
        <constructor-arg name="sqlSessionFactory" ref="sqlSessionFactory"/>
    </bean>

    <!-- Transaction Manager -->
    <bean id="transactionManager"
        class="org.springframework.jdbc.datasource.DataSourceTransactionManager">
        <property name="dataSource" ref="dataSource"/>
    </bean>

    <tx:annotation-driven transaction-manager="transactionManager"/>

</beans>
```

### 7. JUnit Test Pattern

```java
package egovframework.example.sample.service;

import static org.junit.Assert.*;
import java.util.List;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.test.context.ContextConfiguration;
import org.springframework.test.context.junit4.SpringJUnit4ClassRunner;

@RunWith(SpringJUnit4ClassRunner.class)
@ContextConfiguration(locations = {
    "classpath*:egovframework/spring/**/*.xml"
})
public class SampleServiceTest {

    @Autowired
    private SampleService sampleService;

    private SampleVO testVO;

    @Before
    public void setUp() {
        testVO = new SampleVO();
        testVO.setName("Test Name");
        testVO.setDescription("Test Description");
    }

    @Test
    public void testSelectSampleList() throws Exception {
        List<SampleVO> result = sampleService.selectSampleList();
        assertNotNull(result);
    }

    @Test
    public void testInsertSample() throws Exception {
        sampleService.insertSample(testVO);
        assertNotNull(testVO.getId());
    }

    @Test
    public void testSelectSample() throws Exception {
        SampleVO result = sampleService.selectSample("SAMPLE_1");
        // assertNotNull(result);
    }
}
```

### 8. Mock Test Pattern

```java
package egovframework.example.sample.service;

import static org.mockito.Mockito.*;
import static org.junit.Assert.*;
import java.util.ArrayList;
import java.util.List;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.runners.MockitoJUnitRunner;

@RunWith(MockitoJUnitRunner.class)
public class SampleServiceMockTest {

    @Mock
    private SampleDAO sampleDAO;

    @InjectMocks
    private SampleService sampleService;

    @Before
    public void setUp() {
        // Mockito 초기화
    }

    @Test
    public void testSelectSampleList() throws Exception {
        // Given
        when(sampleDAO.selectSampleList()).thenReturn(new ArrayList<>());

        // When
        List<SampleVO> result = sampleService.selectSampleList();

        // Then
        assertNotNull(result);
        verify(sampleDAO, times(1)).selectSampleList();
    }
}
```

## Security Analysis (SpotBugs)

### SpotBugs 설치

1. Eclipse Marketplace에서 SpotBugs 설치
2. FindSecurityBugs 플러그인 다운로드 (https://find-sec-bugs.github.io/)
3. Eclipse > Preferences > SpotBugs > Plugins and misc settings에서 플러그인 추가

### 주요 탐지 규칙

| 보안 약점 | Detector | 설명 |
|-----------|----------|------|
| SQL Injection | SqlInjectionDetector | PreparedStatement 미사용 검사 |
| XSS | XssServletDetector, XssMvcApiDetector | 스크립트 삽입 검사 |
| CSRF | SpringCsrfProtectionDisabledDetector | CSRF 방어 비활성화 검사 |
| 하드코드된 비밀번호 | ConstantPasswordDetector | 고정 비밀번호 검사 |
| 취약한 암호화 | DesUsageDetector, TDesUsageDetector | 취약한 알고리즘 검사 |
| 평문 저장 | UnencryptedSocketDetector | 암호화 미사용 검사 |

### 실행 방법

1. 프로젝트 우클릭 > SpotBugs > Find Bugs
2. SpotBugs Perspective에서 결과 확인
3. 더블클릭으로 소스라인으로 이동

## Build Configuration

### Maven (pom.xml)

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0
    http://maven.apache.org/maven-v4_0_0.xsd">

    <modelVersion>4.0.0</modelVersion>

    <groupId>egovframework.example</groupId>
    <artifactId>sample</artifactId>
    <version>1.0.0-SNAPSHOT</version>
    <packaging>war</packaging>

    <properties>
        <java.version>17</java.version>
        <maven.compiler.source>17</maven.compiler.source>
        <maven.compiler.target>17</maven.compiler.target>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
        <egovframework.version>4.3.0</egovframework.version>
        <spring.version>5.3.37</spring.version>
    </properties>

    <dependencies>
        <!-- eGovFrame -->
        <dependency>
            <groupId>egovframework.rte</groupId>
            <artifactId>egovframework.rte.ptl</artifactId>
            <version>${egovframework.version}</version>
        </dependency>

        <!-- Spring -->
        <dependency>
            <groupId>org.springframework</groupId>
            <artifactId>spring-context</artifactId>
            <version>${spring.version}</version>
        </dependency>
        <dependency>
            <groupId>org.springframework</groupId>
            <artifactId>spring-webmvc</artifactId>
            <version>${spring.version}</version>
        </dependency>
        <dependency>
            <groupId>org.springframework</groupId>
            <artifactId>spring-test</artifactId>
            <version>${spring.version}</version>
            <scope>test</scope>
        </dependency>

        <!-- MyBatis -->
        <dependency>
            <groupId>org.mybatis</groupId>
            <artifactId>mybatis</artifactId>
            <version>3.5.13</version>
        </dependency>
        <dependency>
            <groupId>org.mybatis</groupId>
            <artifactId>mybatis-spring</artifactId>
            <version>2.1.2</version>
        </dependency>

        <!-- Database -->
        <dependency>
            <groupId>oracle</groupId>
            <artifactId>ojdbc8</artifactId>
            <version>19.3</version>
        </dependency>
        <dependency>
            <groupId>com.zaxxer</groupId>
            <artifactId>HikariCP</artifactId>
            <version>5.0.1</version>
        </dependency>

        <!-- Logging -->
        <dependency>
            <groupId>org.slf4j</groupId>
            <artifactId>slf4j-api</artifactId>
            <version>2.0.9</version>
        </dependency>

        <!-- Test -->
        <dependency>
            <groupId>junit</groupId>
            <artifactId>junit</artifactId>
            <version>4.13.2</version>
            <scope>test</scope>
        </dependency>
        <dependency>
            <groupId>org.mockito</groupId>
            <artifactId>mockito-core</artifactId>
            <version>5.5.0</version>
            <scope>test</scope>
        </dependency>
    </dependencies>

    <build>
        <finalName>sample</finalName>
        <plugins>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <version>3.11.0</version>
                <configuration>
                    <source>17</source>
                    <target>17</target>
                </configuration>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-war-plugin</artifactId>
                <version>3.4.0</version>
            </plugin>
        </plugins>
    </build>
</project>
```

## Common Mistakes (자주 하는 실수)

| 실수 | 해결 |
|------|------|
| @Transactional 누락 | Service 계층에 필수, `rollbackFor = Exception.class` 추가 |
| MyBatis where 조건 누락 | `<where>` 태그 또는 `1=1` 패턴 사용 |
| resource 경로 오류 | `classpath*:` prefix 확인 |
| test scope 누락 | `<scope>test</scope>` 명시 |
| VO 직렬화 누락 | `Serializable` 구현 |
| Lombok 어노테이션 무효 | `lombok.config` 설정 확인 |
| Mapper XML 인코딩 오류 | XML 파일 UTF-8 인코딩 확인 |
| WAR 배포 시 404 오류 | context-root 확인 (pom.xml `finalName`) |

## Best Practices

1. **계층 분리**: Controller → Service → DAO 명확히 분리
2. **예외 처리**: Service에서 try-catch 또는 `@ExceptionHandler`
3. **트랜잭션**: Service 계층에서 관리 (`@Transactional`)
4. **명명 규칙**:
   - Controller: `{Domain}Controller`
   - Service: `{Domain}Service`, `{Domain}ServiceImpl`
   - DAO: `{Domain}DAO`
   - Mapper: `{Domain}Mapper.xml`
5. **VO 작성**: Lombok `@Getter`/`@Setter` 사용, `Serializable` 구현
6. **테스트**: Service 계층 위주 단위테스트, Mock 활용
7. **보안**: SpotBugs 정기 실행, SQL Injection 방지

## References

- 전자정부 표준프레임워크: https://www.egovframe.go.kr
- eGovFrame 문서: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3
- Getting Started: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3:gettingstarted
- Maven: http://maven.apache.org/
- MyBatis: https://mybatis.org/
- SpotBugs: https://spotbugs.github.io/
- FindSecurityBugs: https://find-sec-bugs.github.io/

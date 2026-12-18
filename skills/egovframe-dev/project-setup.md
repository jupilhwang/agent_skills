# eGovFrame 프로젝트 생성 가이드

## 개요
전자정부 표준프레임워크 4.3 프로젝트 생성 단계별 가이드

## 사전 요구사항

| 항목 | 권장 버전 | 확인 방법 |
|------|----------|----------|
| JDK | 17 이상 | java -version |
| Eclipse | 4.31.0 (2024-03) | Help > About |
| Maven | 3.8.x 이상 | mvn -version |
| Tomcat | 8.5.x 이상 | - |

## 프로젝트 생성 단계

### 1. 이클립스 플러그인 설치

```
1. Eclipse > Help > Eclipse Marketplace
2. "eGovFrame" 검색 후 설치
3. 이클립스 재시작
```

### 2. 템플릿 프로젝트 생성

```
1. File > New > Other...
2. eGovFrame > eGovFrame Template Project 선택
3. 프로젝트 정보 입력:
   - Project Name: sample
   - Package: egovframework.example
   - Template: Spring MVC, MyBatis
4. Finish
```

### 3. Maven 설정 (pom.xml)

최소 pom.xml 구조:

```xml
<?xml version="1.0" encoding="UTF-8"?>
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
            <groupId>org.springframework</groupId>
            <artifactId>spring-test</artifactId>
            <version>${spring.version}</version>
            <scope>test</scope>
        </dependency>
    </dependencies>
    
    <build>
        <finalName>sample</finalName>
    </build>
</project>
```

### 4. 프로젝트 빌드

```bash
# 이클립스에서
# 프로젝트 우클릭 > Run As > Maven Build
# Goals: clean package

# 또는 명령행
mvn clean package
```

### 5. 서버 등록 및 실행

```
1. Servers 뷰 > Apache > Tomcat 더블클릭
2. Runtime Environment 설정
3. 프로젝트 우클릭 > Add and Remove
4. 실행
```

## 프로젝트 디렉토리 구조

```
sample/
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── egovframework/example/
│   │   │       ├── SampleController.java
│   │   │       ├── sample/
│   │   │       │   ├── service/
│   │   │       │   │   ├── SampleService.java
│   │   │       │   │   └── SampleServiceImpl.java
│   │   │       │   ├── dao/
│   │   │       │   │   └── SampleDAO.java
│   │   │       │   └── vo/
│   │   │       │       └── SampleVO.java
│   │   │       └── cmmn/
│   │   │           └── EgovAbstractDAO.java
│   │   └── resources/
│   │       ├── mapper/
│   │       │   └── sample/
│   │       │       └── SampleMapper.xml
│   │       └── egovframework/
│   │           ├── spring/
│   │           │   ├── context-*.xml
│   │           │   └── mapper-config.xml
│   │           └── properties/
│   │               └── message.properties
│   └── test/
│       └── java/
│           └── egovframework/example/
│               └── sample/
│                   └── service/
│                       └── SampleServiceTest.java
├── pom.xml
└── target/
    └── sample.war
```

## 주요 설정 파일

### web.xml (src/main/webapp/WEB-INF/)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://xmlns.jcp.org/xml/ns/javaee
    http://xmlns.jcp.org/xml/ns/javaee/web-app_3_1.xsd"
    version="3.1">

    <context-param>
        <param-name>contextConfigLocation</param-name>
        <param-value>
            classpath*:egovframework/spring/context-*.xml
        </param-value>
    </context-param>
    
    <listener>
        <listener-class>org.springframework.web.context.ContextLoaderListener</listener-class>
    </listener>
    
    <servlet>
        <servlet-name>dispatcher</servlet-name>
        <servlet-class>org.springframework.web.servlet.DispatcherServlet</servlet-class>
        <init-param>
            <param-name>contextConfigLocation</param-name>
            <param-value>/WEB-INF/spring/egovframework/dispatcher-servlet.xml</param-value>
        </init-param>
        <load-on-startup>1</load-on-startup>
    </servlet>
    
    <servlet-mapping>
        <servlet-name>dispatcher</servlet-name>
        <url-pattern>/</url-pattern>
    </servlet-mapping>
    
    <filter>
        <filter-name>encodingFilter</filter-name>
        <filter-class>org.springframework.web.filter.CharacterEncodingFilter</filter-class>
        <init-param>
            <param-name>encoding</param-name>
            <param-value>UTF-8</param-value>
        </init-param>
    </filter>
    
    <filter-mapping>
        <filter-name>encodingFilter</filter-name>
        <url-pattern>/*</url-pattern>
    </filter-mapping>
</web-app>
```

### dispatcher-servlet.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xmlns:context="http://www.springframework.org/schema/context"
    xmlns:mvc="http://www.springframework.org/schema/mvc"
    xsi:schemaLocation="
        http://www.springframework.org/schema/beans
        http://www.springframework.org/schema/beans/spring-beans-4.0.xsd
        http://www.springframework.org/schema/context
        http://www.springframework.org/schema/context/spring-context-4.0.xsd
        http://www.springframework.org/schema/mvc
        http://www.springframework.org/schema/mvc/spring-mvc-4.0.xsd">

    <context:component-scan base-package="egovframework.example"/>
    <context:annotation-config/>
    
    <mvc:annotation-driven/>
    
    <mvc:resources mapping="/resources/**" location="/resources/"/>
    
    <bean class="org.springframework.web.servlet.view.InternalResourceViewResolver">
        <property name="prefix" value="/WEB-INF/views/"/>
        <property name="suffix" value=".jsp"/>
    </bean>
    
    <mvc:interceptors>
        <mvc:interceptor>
            <mvc:mapping path="/**"/>
            <mvc:exclude-mapping path="/resources/**"/>
            <bean class="egovframework.example.cmmn.interceptor.AuthenticationInterceptor"/>
        </mvc:interceptor>
    </mvc:interceptors>
</beans>
```

## 문제 해결

### 자주 발생하는 문제

| 문제 | 해결 방법 |
|------|----------|
| Maven 의존성 다운로드 실패 | settings.xml 에서 repository 확인 |
| JDK 버전 불일치 | Project > Properties > Java Build Path 확인 |
| WAR 배포 실패 | pom.xml packaging 확인 (war) |
| 404 오류 | context-root 확인 |

### Lombok 설정

```xml
<!-- pom.xml -->
<dependency>
    <groupId>org.projectlombok</groupId>
    <artifactId>lombok</artifactId>
    <version>1.18.30</version>
    <scope>provided</scope>
</dependency>
```

lombok.config 파일 생성:
```properties
lombok.addLombokGeneratedAnnotation = true
```

## 다음 단계

- [MVC 개발](mvc-development.md)
- [MyBatis 매퍼](mybatis-mapper.md)
- [단위테스트](unit-testing.md)

# MSA 템플릿 프로젝트 가이드 (eGovFrame 4.3)

## 개요

eGovFrame 기반의 마이크로서비스 아키텍처(MSA) 애플리케이션 개발을 위한 MSA Template Project 생성 마법사를 제공한다.  
Spring Boot + Spring Cloud 기반으로 행정/공공기관 서비스에 적합한 클라우드 네이티브 아키텍처를 지원한다.

## MSA 아키텍처 구성

eGovFrame MSA 템플릿은 다음 서비스들로 구성된다:

```
┌─────────────────────────────────────────────────────────┐
│                    Client (Browser/App)                 │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│              API Gateway (port: 8000)                   │
│              Spring Cloud Gateway                       │
└────┬────────────┬────────────┬────────────┬─────────────┘
     │            │            │            │
┌────▼────┐ ┌────▼────┐ ┌────▼────┐ ┌────▼────┐
│  User   │ │ Board   │ │ Portal  │ │Reserve  │
│ Service │ │ Service │ │ Service │ │ Service │
│(user-   │ │(board-  │ │(portal- │ │(reserve-│
│service) │ │service) │ │service) │ │service) │
└────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘
     │            │            │            │
┌────▼────────────▼────────────▼────────────▼────────────┐
│          Service Discovery (port: 8761)                 │
│          Netflix Eureka                                 │
└─────────────────────────┬───────────────────────────────┘
                          │
┌─────────────────────────▼───────────────────────────────┐
│          Config Server (port: 8888)                     │
│          Spring Cloud Config                            │
└─────────────────────────────────────────────────────────┘
```

---

## 1. MSA Template Project 생성 방법

### 마법사 실행

```
File > New > eGovFrame MSA Template Project
(eGovFrame Perspective 내에서)
또는
Ctrl+N → eGovFrame > eGovFrame MSA Template Project → Next
```

### 생성 단계

**Step 1**: 프로젝트 설정
- Project Name 입력
- Target Runtime 선택
- Maven 설정 (Group Id, Artifact Id, Version)

**Step 2**: MSA 구성 옵션 선택
- 포함할 서비스 모듈 선택
- **Finish** 클릭

---

## 2. MSA 서비스 구성 및 시작 순서

서비스 간 의존 관계로 인해 **반드시 아래 순서대로** 기동해야 한다:

```
1. config-server   (8888)  - 설정 서버 (가장 먼저 기동)
2. discovery       (8761)  - 서비스 레지스트리
3. apigateway      (8000)  - API 게이트웨이
4. user-service    (random port)
5. board-service   (random port)
6. portal-service  (random port)
7. reserve-*-service (random port)
```

### 기동 스크립트 예시

```bash
#!/bin/bash
# 각 서비스 디렉토리에서 순서대로 실행

cd config-server && mvn spring-boot:run &
sleep 10

cd ../discovery && mvn spring-boot:run &
sleep 10

cd ../apigateway && mvn spring-boot:run &
sleep 5

cd ../user-service && mvn spring-boot:run &
cd ../board-service && mvn spring-boot:run &
cd ../portal-service && mvn spring-boot:run &
```

---

## 3. 각 서비스 핵심 설정

### Config Server (config-server)

`application.yml`:

```yaml
server:
  port: 8888

spring:
  application:
    name: config-server
  cloud:
    config:
      server:
        git:
          uri: https://github.com/your-org/egov-config
          default-label: main
        # 로컬 파일 사용 시
        native:
          search-locations: classpath:/config
  profiles:
    active: native
```

### Service Discovery (discovery - Eureka Server)

`application.yml`:

```yaml
server:
  port: 8761

spring:
  application:
    name: discovery-service

eureka:
  instance:
    hostname: localhost
  client:
    registerWithEureka: false
    fetchRegistry: false
    serviceUrl:
      defaultZone: http://${eureka.instance.hostname}:${server.port}/eureka/
  server:
    wait-time-in-ms-when-sync-empty: 5
```

### API Gateway

`application.yml`:

```yaml
server:
  port: 8000

spring:
  application:
    name: apigateway-service
  cloud:
    gateway:
      routes:
        - id: user-service
          uri: lb://USER-SERVICE
          predicates:
            - Path=/user-service/**
          filters:
            - RewritePath=/user-service/(?<segment>.*), /${segment}
            - AuthorizationHeaderFilter
        - id: board-service
          uri: lb://BOARD-SERVICE
          predicates:
            - Path=/board-service/**
          filters:
            - RewritePath=/board-service/(?<segment>.*), /${segment}
        - id: portal-service
          uri: lb://PORTAL-SERVICE
          predicates:
            - Path=/portal-service/**

eureka:
  client:
    serviceUrl:
      defaultZone: http://localhost:8761/eureka/
```

### 개별 마이크로서비스 (예: user-service)

`application.yml`:

```yaml
server:
  port: 0   # 랜덤 포트 (여러 인스턴스 실행 가능)

spring:
  application:
    name: user-service
  config:
    import: optional:configserver:http://localhost:8888
  datasource:
    url: jdbc:mysql://localhost:3306/userdb
    username: ${DB_USER}
    password: ${DB_PASS}
  jpa:
    hibernate:
      ddl-auto: update

mybatis:
  mapper-locations: classpath*:mapper/**/*.xml

eureka:
  instance:
    instance-id: ${spring.application.name}:${spring.application.instance_id:${random.value}}
  client:
    serviceUrl:
      defaultZone: http://localhost:8761/eureka/
```

---

## 4. MSA 서비스 개발 패턴

### Feign Client (서비스 간 통신)

```java
package egovframework.msa.board.client;

import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import egovframework.msa.user.service.UserVO;

@FeignClient(name = "user-service")
public interface UserServiceClient {

    @GetMapping("/users/{userId}")
    UserVO getUser(@PathVariable("userId") String userId);
}
```

### 서비스 간 통신 활성화

```java
@SpringBootApplication
@EnableFeignClients
@EnableDiscoveryClient
public class BoardServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(BoardServiceApplication.class, args);
    }
}
```

### Circuit Breaker (Resilience4j)

```java
import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;

@Service
public class BoardService {

    private final UserServiceClient userServiceClient;

    @CircuitBreaker(name = "userService", fallbackMethod = "getUserFallback")
    public UserVO getUserInfo(String userId) {
        return userServiceClient.getUser(userId);
    }

    // Fallback 메서드
    public UserVO getUserFallback(String userId, Throwable t) {
        UserVO fallback = new UserVO();
        fallback.setUserId(userId);
        fallback.setUserName("Unknown");
        return fallback;
    }
}
```

---

## 5. Docker Compose로 MSA 전체 환경 구성

```yaml
version: '3.8'

services:
  config-server:
    build: ./config-server
    ports:
      - "8888:8888"
    networks:
      - egov-msa-network

  discovery:
    build: ./discovery
    ports:
      - "8761:8761"
    depends_on:
      - config-server
    networks:
      - egov-msa-network

  apigateway:
    build: ./apigateway
    ports:
      - "8000:8000"
    depends_on:
      - discovery
    networks:
      - egov-msa-network

  user-service:
    build: ./user-service
    depends_on:
      - discovery
      - db
    networks:
      - egov-msa-network

  board-service:
    build: ./board-service
    depends_on:
      - discovery
      - db
    networks:
      - egov-msa-network

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: root
      MYSQL_DATABASE: egovmsa
    ports:
      - "3306:3306"
    networks:
      - egov-msa-network

networks:
  egov-msa-network:
    driver: bridge
```

---

## 6. MSA 모니터링

### Eureka Dashboard

```
http://localhost:8761
```
등록된 서비스 목록과 상태 확인 가능

### Actuator 엔드포인트 활성화

```yaml
management:
  endpoints:
    web:
      exposure:
        include: health,info,metrics,env
  endpoint:
    health:
      show-details: always
```

### Zipkin (분산 트레이싱) 설정

```yaml
spring:
  zipkin:
    base-url: http://localhost:9411
  sleuth:
    sampler:
      probability: 1.0
```

---

## 7. MSA 관련 의존성 (pom.xml)

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.cloud</groupId>
            <artifactId>spring-cloud-dependencies</artifactId>
            <version>2021.0.8</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- Eureka Client -->
    <dependency>
        <groupId>org.springframework.cloud</groupId>
        <artifactId>spring-cloud-starter-netflix-eureka-client</artifactId>
    </dependency>

    <!-- Config Client -->
    <dependency>
        <groupId>org.springframework.cloud</groupId>
        <artifactId>spring-cloud-starter-config</artifactId>
    </dependency>

    <!-- Gateway (apigateway만) -->
    <dependency>
        <groupId>org.springframework.cloud</groupId>
        <artifactId>spring-cloud-starter-gateway</artifactId>
    </dependency>

    <!-- Feign Client -->
    <dependency>
        <groupId>org.springframework.cloud</groupId>
        <artifactId>spring-cloud-starter-openfeign</artifactId>
    </dependency>

    <!-- Circuit Breaker -->
    <dependency>
        <groupId>org.springframework.cloud</groupId>
        <artifactId>spring-cloud-starter-circuitbreaker-resilience4j</artifactId>
    </dependency>
</dependencies>
```

---

## 참고

- eGovFrame MSA 교육 소스: https://github.com/eGovFramework/egovframe-msa-edu
- MSA 포털 튜토리얼: https://okdevtv.com/mib/egov/msa
- eGovFrame MSA 공식 가이드: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3

# Docker 배포 가이드 (eGovFrame 4.3)

## 개요

eGovFrame 프로젝트를 Docker 컨테이너로 패키징하고 배포하는 방법을 설명한다.  
Maven의 `docker-maven-plugin`(fabric8)을 활용하여 WAR 파일을 Docker 이미지로 빌드하고 실행한다.

## 전제 조건

- Docker Desktop 설치 및 실행 중
- Maven 프로젝트 (WAR 패키징)
- JDK 17+

---

## 1. Dockerfile 작성

### 기본 Dockerfile (Tomcat 기반)

```dockerfile
# Tomcat 9 + JDK 17 기반 이미지
FROM tomcat:9.0-jdk17-temurin

LABEL maintainer="your-name@example.com"
LABEL version="1.0"

# 기존 ROOT 웹앱 제거
RUN rm -rf /usr/local/tomcat/webapps/ROOT

# WAR 파일을 ROOT로 복사 (context root: /)
COPY target/*.war /usr/local/tomcat/webapps/ROOT.war

# 한글 인코딩 설정
ENV JAVA_OPTS="-Dfile.encoding=UTF-8 -Dspring.profiles.active=prod"

# Tomcat 기본 포트
EXPOSE 8080

CMD ["catalina.sh", "run"]
```

### 멀티 스테이지 Dockerfile (빌드 포함)

```dockerfile
# 1단계: Maven 빌드
FROM maven:3.9.4-eclipse-temurin-17 AS build

WORKDIR /app
COPY pom.xml .
# 의존성 캐시 레이어
RUN mvn dependency:go-offline -B

COPY src ./src
RUN mvn clean package -DskipTests

# 2단계: 실행 이미지
FROM tomcat:9.0-jdk17-temurin

RUN rm -rf /usr/local/tomcat/webapps/ROOT

COPY --from=build /app/target/*.war /usr/local/tomcat/webapps/ROOT.war

ENV JAVA_OPTS="-Dfile.encoding=UTF-8"

EXPOSE 8080

CMD ["catalina.sh", "run"]
```

---

## 2. Maven docker-maven-plugin 설정

`pom.xml`에 fabric8 docker-maven-plugin 추가:

```xml
<build>
    <plugins>
        <!-- ... 기존 플러그인 ... -->

        <plugin>
            <groupId>io.fabric8</groupId>
            <artifactId>docker-maven-plugin</artifactId>
            <version>0.43.4</version>
            <configuration>
                <!-- Docker 이미지 빌드 설정 -->
                <images>
                    <image>
                        <!-- 이미지명: registry/name:tag -->
                        <name>egov/${project.artifactId}:${project.version}</name>
                        <alias>${project.artifactId}</alias>
                        <build>
                            <!-- Dockerfile 위치 (src/main/docker/Dockerfile) -->
                            <dockerFileDir>${project.basedir}/src/main/docker</dockerFileDir>
                            <!-- 또는 인라인 빌드 설정 -->
                            <!--
                            <from>tomcat:9.0-jdk17-temurin</from>
                            <assembly>
                                <descriptorRef>artifact</descriptorRef>
                            </assembly>
                            <ports>
                                <port>8080</port>
                            </ports>
                            -->
                        </build>
                        <run>
                            <ports>
                                <port>8080:8080</port>
                            </ports>
                            <wait>
                                <http>
                                    <url>http://localhost:8080</url>
                                    <method>GET</method>
                                    <status>200..399</status>
                                </http>
                                <time>60000</time>
                            </wait>
                        </run>
                    </image>
                </images>
            </configuration>
            <!-- Maven 라이프사이클과 연동 -->
            <executions>
                <execution>
                    <id>build-docker-image</id>
                    <phase>package</phase>
                    <goals>
                        <goal>build</goal>
                    </goals>
                </execution>
            </executions>
        </plugin>
    </plugins>
</build>
```

### Dockerfile을 src/main/docker에 배치할 경우

```
src/
└── main/
    ├── docker/
    │   └── Dockerfile
    ├── java/
    └── webapp/
```

---

## 3. Maven 명령어

### 이미지 빌드

```bash
# WAR 빌드 + Docker 이미지 빌드
mvn clean package docker:build

# 테스트 스킵
mvn clean package -DskipTests docker:build
```

### 컨테이너 실행

```bash
# Maven으로 실행
mvn docker:run

# Docker CLI로 직접 실행
docker run -d \
  --name egov-app \
  -p 8080:8080 \
  -e JAVA_OPTS="-Dfile.encoding=UTF-8" \
  egov/sample:1.0.0-SNAPSHOT
```

### 이미지/컨테이너 관리

```bash
# 실행 중인 컨테이너 확인
docker ps

# 로그 확인
docker logs -f egov-app

# 컨테이너 중지
mvn docker:stop
# 또는
docker stop egov-app

# 이미지 목록 확인
docker images | grep egov
```

---

## 4. Docker Compose (로컬 개발 환경)

`docker-compose.yml`:

```yaml
version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: src/main/docker/Dockerfile
    image: egov/sample:latest
    container_name: egov-app
    ports:
      - "8080:8080"
    environment:
      - JAVA_OPTS=-Dfile.encoding=UTF-8 -Dspring.profiles.active=docker
      - DB_HOST=db
      - DB_PORT=3306
    depends_on:
      db:
        condition: service_healthy
    networks:
      - egov-network

  db:
    image: mysql:8.0
    container_name: egov-db
    environment:
      MYSQL_ROOT_PASSWORD: root
      MYSQL_DATABASE: egovdb
      MYSQL_USER: egov
      MYSQL_PASSWORD: egov1234
    ports:
      - "3306:3306"
    volumes:
      - db-data:/var/lib/mysql
      - ./sql/init.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "localhost"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - egov-network

networks:
  egov-network:
    driver: bridge

volumes:
  db-data:
```

```bash
# 전체 스택 실행
docker-compose up -d

# 로그 확인
docker-compose logs -f app

# 중지
docker-compose down

# 볼륨 포함 삭제
docker-compose down -v
```

---

## 5. Spring 설정 프로파일 분리

`applicationContext-db.xml` (Docker 환경용):

```xml
<!-- application.properties (docker 프로파일) -->
<!-- src/main/resources/application-docker.properties -->
```

`src/main/resources/application-docker.properties`:

```properties
# Docker 환경 DB 설정
db.driver=com.mysql.cj.jdbc.Driver
db.url=jdbc:mysql://db:3306/egovdb?useUnicode=true&characterEncoding=UTF-8
db.username=egov
db.password=egov1234
```

`applicationContext.xml` 수정:

```xml
<!-- PropertyPlaceholderConfigurer -->
<context:property-placeholder
    location="classpath:application.properties,
              classpath:application-${spring.profiles.active:local}.properties"
    ignore-resource-not-found="true"/>
```

---

## 6. 주의사항 / 자주 발생하는 문제

| 문제 | 원인 | 해결 |
|------|------|------|
| 한글 깨짐 | JVM 인코딩 미설정 | `JAVA_OPTS=-Dfile.encoding=UTF-8` 추가 |
| DB 연결 실패 | 컨테이너 간 hostname 오류 | `docker-compose`의 서비스명을 DB 호스트로 사용 |
| WAR 배포 실패 | 메모리 부족 | `-Xmx512m` JVM 옵션 추가 |
| 포트 충돌 | 호스트 포트 사용 중 | `-p 8081:8080`으로 외부 포트 변경 |
| 이미지 용량 큼 | 불필요한 레이어 | 멀티 스테이지 빌드 사용 |
| 로그 미출력 | log4j 설정 | `ConsoleAppender` 설정 확인 |

---

## 7. eGovFrame Docker 배포 참고

- **eGovFrame Dev 4.2 Docker 가이드**: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.2:dep:build_tool:docker
- **fabric8 docker-maven-plugin**: https://dmp.fabric8.io
- **eGovFrame GitHub**: https://github.com/eGovFramework/egovframe-development

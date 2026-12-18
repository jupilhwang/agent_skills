# eGovFrame Gradle 빌드 가이드

## 개요
전자정부 표준프레임워크 4.3 프로젝트의 Gradle 기반 빌드 설정 가이드

## Gradle이란?

Gradle은 Groovy 기반의 오픈소스 빌드 도구로, Ant의 유연성과 Maven의 관례를 결합했습니다.

### Gradle 특징

| 특징 | 설명 |
|------|------|
| 유연성 | Ant처럼 범용 빌드 도구 |
| 구조화 | Maven과 같은 빌드 프레임워크 |
| DSL | Groovy 기반의 코드 스타일 설정 |
| Gradle Wrapper | Gradle 설치 없이 빌드 가능 |
| 멀티 프로젝트 | 다중 프로젝트 빌드 지원 |

## Gradle 설치

### Gradle Wrapper 사용 (권장)

```bash
# 프로젝트 루트에서
gradle wrapper --gradle-version=8.5

# 또는
./gradlew wrapper
```

### settings.gradle

```groovy
rootProject.name = 'sample'
```

## 프로젝트 구조

```
sample/
├── src/
│   ├── main/
│   │   ├── java/
│   │   └── resources/
│   └── test/
│       └── java/
├── build.gradle
├── settings.gradle
├── gradlew
└── gradlew.bat
```

## build.gradle 설정

### 기본 플러그인 설정

```groovy
plugins {
    id 'java'
    id 'war'
}

group = 'egovframework.example'
version = '1.0.0-SNAPSHOT'

// Java 버전
java {
    sourceCompatibility = JavaVersion.VERSION_17
    targetCompatibility = JavaVersion.VERSION_17
}

// 인코딩
tasks.withType(JavaCompile) {
    options.encoding = 'UTF-8'
}

// WAR 파일 이름
war {
    baseName = 'sample'
    destinationDirectory = file('target')
}

// 웹 디렉토리
webAppDirName = 'src/main/webapp'
```

### repositories 설정

```groovy
repositories {
    mavenLocal()
    mavenCentral()
    
    // eGovFrame Maven 저장소
    maven {
        url 'https://maven.egovframe.go.kr/maven'
    }
    
    // 사내 저장소
    maven {
        url 'https://repo.company.com/repository/internal'
    }
}
```

### 의존성 설정

```groovy
dependencies {
    // eGovFrame
    implementation 'egovframework.rte:egovframework.rte.ptl:4.3.0'
    implementation 'egovframework.rte:egovframework.rte.psl.dataaccess:4.3.0'
    implementation 'egovframework.rte:egovframework.rte.fdl.idgnr:4.3.0'
    implementation 'egovframework.rte:egovframework.rte.fdl.property:4.3.0'
    
    // Spring
    implementation 'org.springframework:spring-context:5.3.37'
    implementation 'org.springframework:spring-webmvc:5.3.37'
    implementation 'org.springframework:spring-jdbc:5.3.37'
    implementation 'org.springframework:spring-tx:5.3.37'
    
    // Provided (WAS에서 제공)
    providedCompile 'javax.servlet:javax.servlet-api:4.0.1'
    providedCompile 'javax.servlet.jsp:javax.servlet.jsp-api:2.3.3'
    providedCompile 'javax.servlet:jstl:1.2'
    
    // MyBatis
    implementation 'org.mybatis:mybatis:3.5.13'
    implementation 'org.mybatis:mybatis-spring:2.1.2'
    
    // Database
    implementation 'com.zaxxer:HikariCP:5.0.1'
    runtimeOnly 'com.h2database:h2:2.2.224'
    runtimeOnly 'com.oracle.database.jdbc:ojdbc8:21.9.0.0'
    
    // Logging
    implementation 'org.slf4j:slf4j-api:2.0.9'
    implementation 'org.slf4j:slf4j-simple:2.0.9'
    
    // Lombok
    compileOnly 'org.projectlombok:lombok:1.18.30'
    annotationProcessor 'org.projectlombok:lombok:1.18.30'
    
    // Test
    testImplementation 'junit:junit:4.13.2'
    testImplementation 'org.springframework:spring-test:5.3.37'
    testImplementation 'org.mockito:mockito-core:5.5.0'
}
```

### 의존성 구성 (Configurations)

| 구성 | 설명 |
|------|------|
| implementation | 프로젝트 컴파일 및 실행에 필요 |
| compileOnly | 컴파일 시에만 필요 |
| runtimeOnly | 실행 시에만 필요 |
| testCompileOnly | 테스트 컴파일 시에만 필요 |
| testRuntimeOnly | 테스트 실행 시에만 필요 |
| providedCompile | 컴파일 필요, WAR에 포함 안됨 |
| providedRuntime | 실행 필요, WAR에 포함 안됨 |

### excluding 의존성

```groovy
implementation('egovframework.rte:org.egovframe.rte.ptl.mvc:4.3.0') {
    exclude group: 'commons-logging'
    exclude module: 'log4j-over-slf4j'
}
```

## Build Lifecycle

### 3단계 빌드 과정

1. **초기화 (Initialization)**
   - 프로젝트 결정 및 Project 객체 생성
   - settings.gradle에서 프로젝트 구성

2. **구성 (Configuration)**
   - 모든 프로젝트의 빌드 스크립트 실행
   - Task 생성 및 설정

3. **실행 (Execution)**
   - 실행 대상 Task 결정
   - 선택된 Task 실행

### 주요 Task

```bash
# 빌드
./gradlew build

# 컴파일
./gradlew compileJava

# 테스트
./gradlew test

# WAR 생성
./gradlew war

# 의존성 Tree
./gradlew dependencies

# 빌드 클린
./gradlew clean

# 특정 Task
./gradlew compileJava --info
```

## 멀티 프로젝트 구성

### settings.gradle

```groovy
rootProject.name = 'parent-project'

include 'module-web'
include 'module-service'
include 'module-dao'
include 'module-common'
```

### 전체 build.gradle 예시

```groovy
plugins {
    id 'java-war'
    id 'eclipse'
}

group = 'egovframework.example'
version = '1.0.0'

java {
    sourceCompatibility = JavaVersion.VERSION_17
    targetCompatibility = JavaVersion.VERSION_17
}

repositories {
    mavenLocal()
    mavenCentral()
    maven { url 'https://maven.egovframe.go.kr/maven' }
}

dependencies {
    // eGovFrame
    implementation 'egovframework.rte:org.egovframe.rte.ptl.mvc:4.3.0'
    implementation 'egovframework.rte:org.egovframe.rte.psl.dataaccess:4.3.0'
    
    // Spring
    implementation 'org.springframework:spring-context:5.3.37'
    implementation 'org.springframework:spring-webmvc:5.3.37'
    
    // Servlet (Provided)
    providedCompile 'javax.servlet:javax.servlet-api:4.0.1'
    providedCompile 'javax.servlet.jsp:jsp-api:2.3.3'
    providedCompile 'javax.servlet:jstl:1.2'
    
    // Test
    testImplementation 'junit:junit:4.13.2'
    testImplementation 'org.springframework:spring-test:5.3.37'
}

war {
    archiveFileName = 'sample.war'
}

test {
    useJUnit()
    reports {
        junitXml.required = true
        html.required = true
    }
}
```

## Eclipse 통합 (Buildship)

### Eclipse에서 Gradle 프로젝트 가져오기

```
1. File > Import...
2. Gradle > Gradle Project
3. Project root directory 선택
4. Gradle wrapper 확인
5. Finish
```

### Gradle Tasks 뷰

```
Window > Show View > Other... > Gradle > Gradle Tasks
```

## 문제 해결

| 문제 | 해결 방법 |
|------|----------|
| 의존성 다운로드 실패 | settings.gradle에 repository 확인 |
| JDK 버전 불일치 | sourceCompatibility 확인 |
| Gradle 버전 충돌 | gradle-wrapper.properties 수정 |
| 메모리 부족 | org.gradle.jvmargs 설정 증가 |
| 빌드 느림 | daemon, parallel, configureOnDemand 옵션 활성화 |

### 성능 최적화

```groovy
// gradle.properties
org.gradle.jvmargs=-Xmx2048m -XX:MaxMetaspaceSize=512m
org.gradle.daemon=true
org.gradle.parallel=true
org.gradle.configureondemand=true
org.gradle.caching=true
```

## Maven에서 Gradle로 전환

```bash
# Maven 프로젝트의 경우
gradle init --type basic --dsl groovy

# 또는 수동으로 build.gradle 작성
```

### POM 비교

| POM (Maven) | build.gradle (Gradle) |
|-------------|---------------------|
| \<groupId\> | group |
| \<artifactId\> | (project name) |
| \<version\> | version |
| \<packaging\> | plugins { id 'war' } |
| \<dependencies\> | dependencies |
| \<properties\> | ext 또는 def |

## 다음 단계

- [Docker 배포](docker-deployment.md) - 컨테이너화
- [보안 분석](../security-analysis.md) - SpotBugs 활용

# 통합빌드 (Integration Build / CI)

## 개요

통합빌드(Integration Build)는 각 개발자들이 개인 빌드 과정을 거쳐 작성한 코드들을 통합하여 실행 가능한 산출물로 만들어 내는 일련의 과정이다.  
**지속적 통합(CI, Continuous Integration)** 은 팀원이 하루에 한 번 이상 자주 통합하는 소프트웨어 개발 Practice이며, 전자정부 표준프레임워크는 **Jenkins**를 CI 서버로 채택한다.

## CI 효과 및 특징

### CI 특징

| 특징 | 설명 |
|------|------|
| 소스 코드 일관성 유지 | 소스 관리 시스템(SVN/Git)과 연동 필수 |
| 자동 빌드 | CI 툴(Jenkins)에 의해 자동으로 빌드 수행 |
| 자동 테스트 | 소스 검증과 함께 기능/비기능 테스트를 매번 검증 |
| 일일 체크아웃과 빌드 | 빌드 주기가 길수록 오류 발생 확률 증가 |

### CI 효과

- 흔히 발생하는 일반적인 위험을 줄여준다
- 에러를 초기에 발견할 수 있다
- 잘 동작하고 에러가 거의 없는 S/W를 유지할 수 있다
- 언제 어느 때라도 배포할 수 있는 S/W를 생성해낸다
- 반복적인 수작업을 줄여준다
- 프로젝트 가시성을 좋게 해준다

## CI 구성 요소

```
개발자 PC
    │ commit/push
    ▼
형상관리 서버 (SVN / Git)
    │ SCM Polling 또는 Webhook
    ▼
CI 서버 (Jenkins)
    │ checkout → build → test → package
    ▼
빌드 산출물 (WAR / JAR)
    │ 배포
    ▼
WAS (Tomcat / JBoss 등)
```

## Jenkins 소개

### 특징

- **쉬운 설치**: `jenkins.war` 형태로 Servlet Container에 배포
- **웹 기반 UI**: 쉬운 설정 및 즉각적인 피드백
- **플러그인 기반 확장성**: Maven, SVN, Git, Slack 등 다양한 플러그인
- **깔끔한 문서 및 API**

### 주요 기능

| 기능 | 설명 |
|------|------|
| 소프트웨어 자동 빌드 | 빌드 주기에 따른 일일/주간 빌드 기능 |
| 지속적 빌드 검증 | SCM Polling 기능을 통한 최신 코드 기반 빌드 |
| 지속적 빌드 테스트 | 테스트 슈트 실행을 통한 코드 품질 검증 |
| 빌드 후속 절차 자동화 | 컴파일된 코드의 패키징 및 테스트 리포팅 |

## Jenkins 설치

### 서버 개발환경(eGovCI) 사용 (권장)

```bash
# eGovCI 다운로드 (전자정부 표준프레임워크 포털)
# URL: https://www.egovframe.go.kr/home/sub.do?menuNo=94
# 파일명: eGovCI-4.3.x.tar.xz (또는 .zip)

# 압축 해제
tar xf eGovCI-4.3.x.tar.xz

# Jenkins 실행 (eGovCI 포함된 Tomcat 사용)
cd eGovCI/bin
./startup.sh   # Linux/Mac
startup.bat    # Windows
```

### 직접 설치 (Ubuntu/CentOS)

```bash
# Ubuntu
wget -q -O - https://pkg.jenkins.io/debian-stable/jenkins.io.key | sudo apt-key add -
sudo sh -c 'echo deb https://pkg.jenkins.io/debian-stable binary/ > /etc/apt/sources.list.d/jenkins.list'
sudo apt-get update && sudo apt-get install jenkins

# CentOS
rpm --import https://pkg.jenkins.io/redhat-stable/jenkins.io-2023.key
sudo wget -O /etc/yum.repos.d/jenkins.repo https://pkg.jenkins.io/redhat-stable/jenkins.repo
sudo yum install jenkins

# 실행
sudo systemctl start jenkins
sudo systemctl enable jenkins
# http://localhost:8080 접속
```

### WAR 파일로 실행

```bash
# Jenkins LTS WAR 다운로드
wget https://get.jenkins.io/war-stable/latest/jenkins.war

# 실행
java -jar jenkins.war --httpPort=8080
```

## Jenkins 기본 시스템 설정

Jenkins 새 작업 등록 전, 기본 시스템을 설정한다.  
**Jenkins 관리 → Tools** 메뉴에서 JDK, Maven, SVN 정보를 등록한다.

### Maven 경로 설정 방법

**1. 서버 개발환경에 포함된 Maven 경로 지정 (인터넷 차단 환경)**

```
Jenkins 관리 → Tools → Maven installations
Name: Maven_3.9.x
MAVEN_HOME: /path/to/eGovCI/maven  # 서버 개발환경 내 Maven 경로
```

**2. Jenkins가 직접 Maven을 자동 관리 (인터넷 허용 환경)**

```
Jenkins 관리 → Tools → Maven installations
[✓] Install automatically
    버전: 3.9.x (Apache Maven 선택)
```

**3. 사용자 정의 settings.xml 지정**

```
Jenkins 관리 → Managed files → Add a new Config
Type: Maven settings.xml
파일 내용: Nexus 저장소 URL, 인증 정보 포함
```

## Maven 프로젝트 CI 파이프라인 설정

### 새 작업(Item) 생성

1. Jenkins 메인 → **새 작업(New Item)** 클릭
2. 아이템 이름 입력 (예: `egovframe-sample-build`)
3. **Maven project** 선택 후 OK

### 소스 코드 관리 (SCM) 설정

```
Source Code Management: Subversion
Repository URL: http://svn-server/repos/project
Credentials: [사용자 계정 추가]
Local module directory: .
```

Git 사용 시:

```
Source Code Management: Git
Repository URL: https://github.com/org/project.git
Branch Specifier: */main
Credentials: [Git 계정 추가]
```

### Build Trigger (빌드 유발) 설정

**SCM Polling (주기적 변경 감지)**

```
[✓] Poll SCM
Schedule: H/5 * * * *   # 5분마다 변경 체크
           H * * * *     # 매 시간 체크
           H 2 * * 1-5   # 평일 오전 2시 체크
```

**Scheduled Build (일정 빌드)**

```
[✓] Build periodically
Schedule: 0 1 * * *    # 매일 새벽 1시
           H 8 * * 1-5  # 평일 오전 8시
```

**Webhook 기반 (SCM Push 이벤트)**

```
[✓] GitHub hook trigger for GITScm polling
또는
[✓] Build when a change is pushed to GitLab (GitLab 플러그인)
```

### Build 설정 (Maven Goals)

```
Build
  Root POM: pom.xml
  Goals and options: clean package -Dmaven.test.skip=false

고급 설정 (프로젝트별 Maven 개별 관리 시)
  [✓] Use private Maven repository
  Local repository: ${WORKSPACE}/.m2
```

**일반적인 Goals 예시**

| 목적 | Goals |
|------|-------|
| 컴파일만 | `clean compile` |
| 테스트 포함 빌드 | `clean package` |
| 테스트 포함 설치 | `clean install` |
| 테스트 건너뛰기 | `clean package -Dmaven.test.skip=true` |
| Sonar 분석 포함 | `clean package sonar:sonar` |

### 빌드 후 조치 (Post-build Actions)

```
[✓] Publish JUnit test result report
    Test report XMLs: target/surefire-reports/**/*.xml

[✓] Archive the artifacts
    Files to archive: target/*.war, target/*.jar

[✓] E-mail Notification
    Recipients: dev-team@example.com
```

## 빌드 실행 및 결과 확인

### 수동 빌드

1. 프로젝트(Item) 선택
2. **빌드 실행 (Build Now)** 클릭
3. 빌드 번호 클릭 → **콘솔 출력 (Console Output)** 으로 진행상황 확인

### 빌드 상태 아이콘

| 아이콘 | 상태 | 설명 |
|--------|------|------|
|  파란색 | SUCCESS | 빌드 성공 |
|  빨간색 | FAILURE | 빌드 실패 (컴파일/테스트 오류) |
|  노란색 | UNSTABLE | 빌드 성공, 테스트 일부 실패 |
|  회색 | NOT_BUILT | 아직 빌드되지 않음 |

### 빌드 산출물 확인

```
Jenkins 홈 → 프로젝트 → 빌드 번호 → 작업공간 (Workspace)
경로: workspace/target/
  - project.war  (Servlet 웹 프로젝트)
  - project.jar  (Java 일반 프로젝트)
```

## 테스트 리포트

JUnit 테스트 결과를 Jenkins에서 시각화한다.

```xml
<!-- pom.xml - Surefire 플러그인 설정 -->
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-surefire-plugin</artifactId>
    <version>3.1.2</version>
    <configuration>
        <reportsDirectory>${project.build.directory}/surefire-reports</reportsDirectory>
    </configuration>
</plugin>
```

**리포트 확인:** 프로젝트 → **테스트 결과 (Test Result)** → 패키지/클래스별 통과/실패/스킵 현황

## Jenkinsfile (Pipeline as Code)

```groovy
// Jenkinsfile (프로젝트 루트에 위치)
pipeline {
    agent any

    tools {
        maven 'Maven_3.9.x'
        jdk   'JDK_17'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Build') {
            steps {
                sh 'mvn clean package -Dmaven.test.skip=false'
            }
        }
        stage('Test') {
            steps {
                sh 'mvn test'
            }
            post {
                always {
                    junit 'target/surefire-reports/**/*.xml'
                }
            }
        }
        stage('Archive') {
            steps {
                archiveArtifacts artifacts: 'target/*.war', fingerprint: true
            }
        }
    }

    post {
        failure {
            emailext subject: "Build Failed: ${env.JOB_NAME}",
                     body: "빌드 실패: ${env.BUILD_URL}",
                     to: 'dev-team@example.com'
        }
        success {
            echo "빌드 성공: ${env.BUILD_NUMBER}"
        }
    }
}
```

## Common Mistakes

| 실수 | 해결 |
|------|------|
| Maven not found | Jenkins Tools에서 Maven 경로 등록 필요 |
| SCM Polling 미작동 | Cron 표현식 오류 확인 (`H` 사용 권장) |
| 빌드 실패 - artifact 없음 | `pom.xml`의 `finalName` 및 packaging 확인 |
| 테스트 리포트 없음 | Surefire 플러그인 설정 및 리포트 경로 확인 |
| 인터넷 차단 환경 빌드 실패 | Nexus 내부 저장소 설정 확인 (nexus-repository.md 참고) |
| Git webhook 미작동 | Jenkins URL 외부 접근 가능 여부 및 Webhook 시크릿 확인 |

## References

- 통합빌드 공식 문서: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3:dep:build_tool:integration_build
- 서버 개발환경 설치 가이드: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3:svrinstall
- Jenkins 공식 문서: https://www.jenkins.io/doc/

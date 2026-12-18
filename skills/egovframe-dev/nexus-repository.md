# Nexus 저장소 관리

## 개요

**Nexus Repository**는 Maven Artifact(라이브러리, WAR, JAR 등)를 중앙에서 관리하는 저장소 서버다.  
전자정부 표준프레임워크 개발환경은 인터넷 차단 환경(공공기관 내부망)을 지원하기 위해 **Nexus를 내부 Maven 저장소**로 운영하도록 권장한다.

> **참고**: 전자정부 표준프레임워크 개발환경에는 Nexus 연동 기능이 포함되어 있으며,  
> Eclipse에서 **eGovFrame > Configuration > Server Connection Management > Nexus** 메뉴로 접근한다.

## Nexus 역할

```
개발자 PC (Maven 빌드)
    │ 의존성 요청
    ▼
Nexus Repository Manager (내부)
    ├── Proxy Repository  ← Maven Central / eGovFrame 원격 저장소 캐싱
    ├── Hosted Repository ← 사내 개발 라이브러리 직접 배포
    └── Group Repository  ← Proxy + Hosted를 하나의 URL로 통합
    │ 캐싱 / 없으면 원격에서 다운로드
    ▼
Maven Central / eGovFrame 공식 저장소 (외부)
```

## Nexus 설치

### 서버 개발환경 내 Nexus 사용 (권장)

eGovCI(서버 개발환경)에는 Nexus가 사전 포함되어 있다.

```bash
# eGovCI 압축 해제 후 Nexus 실행
cd eGovCI/nexus/bin
./nexus start        # Linux/Mac
nexus.bat /start     # Windows

# 접속: http://localhost:8081/nexus
# 기본 관리자: admin / admin123
```

### Nexus OSS 3.x 독립 설치

```bash
# 다운로드: https://help.sonatype.com/repomanager3/product-information/download
wget https://download.sonatype.com/nexus/3/nexus-3.x.x-unix.tar.gz
tar xf nexus-3.x.x-unix.tar.gz

# 실행
cd nexus-3.x.x/bin
./nexus start

# 접속: http://localhost:8081
# 초기 비밀번호: /opt/sonatype/sonatype-work/nexus3/admin.password
```

## Nexus 저장소 구성

### Repository 유형

| 유형 | 설명 | 사용 목적 |
|------|------|----------|
| **proxy** | 외부 저장소의 캐시 역할 | Maven Central, eGovFrame 저장소 프록시 |
| **hosted** | 직접 Artifact를 업로드하는 저장소 | 사내 개발 라이브러리 배포 |
| **group** | 여러 저장소를 하나의 URL로 통합 | 단일 URL로 의존성 관리 |

### eGovFrame 필수 Proxy 저장소 설정

관리자로 접속 후 **Repositories → Create repository**에서 추가:

```
# eGovFrame 공식 저장소 Proxy 추가
Name: egov-proxy
Type: proxy
Remote URL: https://maven.egovframe.go.kr/maven/

# Maven Central Proxy (이미 기본 포함)
Name: central-proxy (기본값 사용)
Remote URL: https://repo1.maven.org/maven2/
```

### Hosted Repository 설정

```
# 사내 Release 저장소
Name: company-releases
Type: hosted
Version policy: Release
Layout policy: Strict

# 사내 Snapshot 저장소  
Name: company-snapshots
Type: hosted
Version policy: Snapshot
```

### Group Repository 설정 (통합 URL)

```
Name: public
Type: group
Member repositories (순서 중요):
  1. company-releases  (사내 라이브러리 우선)
  2. company-snapshots
  3. egov-proxy
  4. central (Maven Central)
```

## Maven settings.xml 설정

모든 개발자 PC의 `~/.m2/settings.xml`에 Nexus 저장소를 설정한다.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<settings xmlns="http://maven.apache.org/SETTINGS/1.0.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="http://maven.apache.org/SETTINGS/1.0.0
          http://maven.apache.org/xsd/settings-1.0.0.xsd">

    <!-- 로컬 저장소 경로 (선택, 기본: ~/.m2/repository) -->
    <localRepository>/path/to/local/repository</localRepository>

    <!-- Nexus 서버 인증 정보 -->
    <servers>
        <server>
            <id>nexus</id>
            <username>admin</username>
            <password>admin123</password>
        </server>
        <server>
            <id>nexus-snapshots</id>
            <username>admin</username>
            <password>admin123</password>
        </server>
    </servers>

    <!-- Nexus를 Mirror로 설정 (모든 외부 요청을 Nexus를 통해 처리) -->
    <mirrors>
        <mirror>
            <id>nexus</id>
            <mirrorOf>*</mirrorOf>
            <url>http://nexus-server:8081/nexus/content/groups/public</url>
        </mirror>
    </mirrors>

    <profiles>
        <profile>
            <id>nexus</id>
            <repositories>
                <repository>
                    <id>nexus</id>
                    <url>http://nexus-server:8081/nexus/content/groups/public</url>
                    <releases><enabled>true</enabled></releases>
                    <snapshots><enabled>true</enabled></snapshots>
                </repository>
            </repositories>
        </profile>
    </profiles>

    <activeProfiles>
        <activeProfile>nexus</activeProfile>
    </activeProfiles>

</settings>
```

## pom.xml 저장소 설정

```xml
<!-- 프로젝트 pom.xml에 저장소 추가 -->
<repositories>
    <!-- eGovFrame 공식 Maven 저장소 -->
    <repository>
        <id>egovframe-releases</id>
        <name>eGovFrame Repository</name>
        <url>https://maven.egovframe.go.kr/maven/</url>
        <releases><enabled>true</enabled></releases>
        <snapshots><enabled>false</enabled></snapshots>
    </repository>

    <!-- 내부 Nexus 사용 시 (settings.xml의 mirror 설정으로 대체 가능) -->
    <repository>
        <id>nexus</id>
        <url>http://nexus-server:8081/nexus/content/groups/public</url>
    </repository>
</repositories>

<!-- Artifact 배포 설정 (mvn deploy 시 사용) -->
<distributionManagement>
    <repository>
        <id>nexus</id>
        <name>Releases</name>
        <url>http://nexus-server:8081/nexus/content/repositories/releases</url>
    </repository>
    <snapshotRepository>
        <id>nexus-snapshots</id>
        <name>Snapshots</name>
        <url>http://nexus-server:8081/nexus/content/repositories/snapshots</url>
    </snapshotRepository>
</distributionManagement>
```

## Artifact 배포 (mvn deploy)

### Release 배포

```bash
# 버전 정보 확인 (SNAPSHOT이 아닌 버전이어야 함)
# pom.xml: <version>1.0.0</version>

mvn clean deploy
# → Nexus releases 저장소에 업로드
```

### Snapshot 배포

```bash
# pom.xml: <version>1.0.0-SNAPSHOT</version>

mvn clean deploy
# → Nexus snapshots 저장소에 업로드
# 같은 버전 재배포 가능 (타임스탬프로 구분)
```

### 수동 Artifact 업로드

```bash
# WAR/JAR 파일을 직접 Nexus에 업로드
mvn deploy:deploy-file \
    -DgroupId=egovframework.example \
    -DartifactId=sample \
    -Dversion=1.0.0 \
    -Dpackaging=war \
    -Dfile=target/sample.war \
    -DrepositoryId=nexus \
    -Durl=http://nexus-server:8081/nexus/content/repositories/releases
```

## Eclipse에서 Nexus 설정 (eGovFrame 통합)

전자정부 표준프레임워크 IDE에서는 Eclipse 플러그인을 통해 Nexus를 직접 관리할 수 있다.

### Nexus 연결 등록

1. **eGovFrame 메뉴 → Configuration → Server Connection Management → Nexus** 선택
2. Preferences 페이지에서 **New** 버튼 클릭
3. Nexus Repository URL 입력:
   ```
   URL: http://nexus-server:8081/nexus
   ```
   >  실제 운영 중인 Nexus Repository 주소를 정확히 입력해야 한다.  
   > 잘못 입력 시 빌드 시 **Missing Artifact 오류**가 발생한다.

4. Release / Snapshots 설정:
   - **Release**: 가장 최신 버전과의 의존관계 설정
   - **Snapshots**: 빌드마다 최신 배포 라이브러리 자동 다운로드

### 프로젝트별 Nexus Repository 적용

1. 프로젝트 우클릭 → **Properties** 선택
2. **eGovFrame → Nexus** 선택
3. 기 설정된 Nexus 정보에서 사용할 Repository 체크박스 선택
4. **OK** 버튼 클릭하여 적용

## Release / Snapshot 구분

| 구분 | 버전 형식 | 재배포 | 사용 시점 |
|------|----------|-------|----------|
| **Release** | `1.0.0` | 불가 (Redeploy 설정 시 가능) | 안정적인 최종 버전 |
| **Snapshot** | `1.0.0-SNAPSHOT` | 가능 (타임스탬프) | 개발 중인 버전 |

## Common Mistakes

| 실수 | 해결 |
|------|------|
| Missing Artifact 오류 | Nexus URL 정확성 확인, eGovFrame 저장소 Proxy 추가 |
| 인증 오류 401 | settings.xml의 `<server>` id와 pom.xml의 `<repository>` id 일치 확인 |
| Snapshot 최신 버전 미반영 | `mvn clean install -U` (강제 업데이트) |
| Release 재배포 실패 | Nexus 저장소의 Redeploy policy 확인 |
| SSL 인증서 오류 | Nexus HTTP 사용 또는 인증서 JVM에 import |
| eGovFrame 의존성 누락 | Nexus에 eGovFrame proxy 저장소 추가 확인 |

## References

- Nexus 관리 공식 문서: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev2:imp:inspection:nexus
- Nexus Repository Manager 3: https://help.sonatype.com/repomanager3
- eGovFrame Maven 저장소: https://maven.egovframe.go.kr/maven/

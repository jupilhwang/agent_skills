# 형상관리 (Configuration Management / SCM)

## 개요

**형상관리(Configuration Management)** 는 시스템 형상요소(개발 소스, 산출물 문서 등)의 기능적·물리적 특성을 문서화하고, 변경을 관리하며, 변경 과정과 실현 상황을 기록·보고하는 기능을 제공한다.

**형상(Configuration)이란?**  
구조도, 프로그램 코드, 코드를 담은 디스크, 설계사양서, 지침서 등 소프트웨어 개발에 필요한 모든 것.

전자정부 표준프레임워크는 **Subversion(SVN)** 을 기본 형상관리 도구로 채택하며, **Subversive Eclipse 플러그인**을 통해 IDE에서 통합 관리한다.

## 형상관리 프로세스

1. **식별**: 소프트웨어가 변경될 만한 부분을 미리 정의한다
2. **버전관리**: 변경 전과 변경 후를 정확히 기록한다
3. **변경관리**: 변경으로 인한 성능 및 품질을 평가한다
4. **형상감사**: 제대로 변경됐는지 확인한다
5. **보고**: 변경사항을 문서화한다

## 소스 버전관리 도구 비교

| 이름 | 분류 | 특징 | 라이선스 |
|------|------|------|---------|
| **CVS** | 중앙집중형 | 초기 버전관리 시스템, 파일 단위 관리, 프로젝트 전체 관리 불가 | GPL |
| **SVN (Subversion)** | 중앙집중형 | CVS 단점 보완, 디렉토리·메타데이터 버전관리, 원자적 커밋 | Apache |
| **Git** | 분산형 | 로컬 전체 저장소 복사, 빠른 속도, 오프라인 작업 가능 | GPL v2 |

### SVN vs Git 상세 비교

| 비교 항목 | SVN | Git |
|----------|-----|-----|
| 방식 | 중앙집중형 | 분산형 |
| 저장소 | 중앙 서버 단일 저장소 | 로컬 + 원격 저장소 |
| 커밋 | 서버에 직접 커밋 | 로컬 커밋 후 push |
| 브랜치 | 디렉토리 복사 방식 (느림) | 포인터 이동 방식 (빠름) |
| 오프라인 작업 | 불가 | 가능 (로컬 커밋) |
| 학습 곡선 | 낮음 | 중간~높음 |
| 공공기관 현장 | 여전히 많이 사용 | 증가 추세 |
| eGovFrame 기본 |  SVN (Subversive) | Git도 지원 |

## SVN 서버 구성 (형상관리 서버)

### VisualSVN Server (Windows 권장)

```bash
# VisualSVN Server 다운로드
# https://www.visualsvn.com/server/download/

# 설치 후 저장소(Repository) 생성
# VisualSVN Server Manager → Repositories → Create New Repository
# Repository Name: project-name
# Repository Type: Regular FSFS repository
```

### svnserve (Linux)

```bash
# Subversion 설치
sudo apt-get install subversion   # Ubuntu/Debian
sudo yum install subversion       # CentOS/RHEL

# 저장소 생성
svnadmin create /var/svn/repos/project-name

# svnserve 실행
svnserve -d -r /var/svn/repos
# SVN URL: svn://server-ip/project-name

# Apache HTTPD를 통한 HTTP 방식 (권장)
# SVN URL: http://server-ip/svn/project-name
```

### 저장소 기본 디렉토리 구조 (권장)

```
project-name/
├── trunk/        # 메인 개발 라인
├── branches/     # 기능 개발, 버그 수정 브랜치
│   ├── feature-login/
│   └── bugfix-issue-123/
└── tags/         # 릴리즈 버전 스냅샷
    ├── v1.0.0/
    └── v1.1.0/
```

## Subversive Eclipse 플러그인 설치

eGovFrame IDE에는 Subversive가 기본 포함되어 있다.

### 버전 확인

1. Eclipse 메뉴 → **Help → About**
2. SVN 아이콘에 마우스 오버하여 버전 확인

### 업데이트 방법

1. **Help → Software Update...**
2. **Available Software** 탭 선택
3. **Subversive Site** 찾아 체크박스 선택
4. **Install...** 클릭

### SVN Connector 설치

Subversive 플러그인과 별도로 SVN Connector가 필요하다:

```
Eclipse Marketplace 검색: "Subversive SVN Connectors"
또는
Update Site: https://download.eclipse.org/technology/subversive/4.8/release/latest/

권장 버전:
- Subversive SVN Connector: 6.0.x 이상
- SVNKit: 1.10.x 이상
```

## SVN Repositories View 사용법

### 저장소 연결

1. **eGovFrame 메뉴 → Configuration → Server Connection Management → Show SVN Repositories View** 클릭
2. **SVN Repositories** View에서 **New Repository Location** 클릭
3. Repository URL 입력:
   ```
   http://svn-server/svn/project-name
   또는
   svn://svn-server/project-name
   ```
4. 사용자 계정 입력 (ID/PW)

### 체크아웃 (Checkout)

```
SVN Repositories View → 저장소 URL 우클릭 → Find/Check Out As...
→ Check out as a project in the workspace
→ Project Name: my-project
→ Finish
```

**명령행 방식:**
```bash
svn checkout http://svn-server/svn/project-name/trunk ./my-project
# 또는
svn co http://svn-server/svn/project-name/trunk ./my-project
```

### 커밋 (Commit)

```
Eclipse Package Explorer → 수정된 파일 또는 프로젝트 우클릭
→ Team → Commit...
→ 변경 메시지 입력
→ 커밋할 파일 선택 체크
→ OK
```

**명령행 방식:**
```bash
svn add new-file.java                          # 새 파일 추가
svn commit -m "feat: 로그인 기능 구현 #123"   # 커밋
```

### 업데이트 (Update)

```
프로젝트 우클릭 → Team → Update to HEAD
또는
Team → Update to Revision... (특정 리비전으로)
```

**명령행 방식:**
```bash
svn update                    # 최신 버전으로 업데이트
svn update -r 1234           # 특정 리비전으로 업데이트
```

### 충돌 해결 (Conflict Resolution)

```
충돌 발생 시 파일에 <<<<<<< .mine / >>>>>>> .r{rev} 표시
→ 파일 편집하여 충돌 해결
→ 우클릭 → Team → Mark as Merged
→ Commit
```

```bash
# 명령행
svn resolve --accept=working conflicted-file.java
svn commit -m "충돌 해결"
```

## SVN 주요 명령어 Quick Reference

| 명령어 | 설명 |
|--------|------|
| `svn checkout URL [dir]` | 저장소 체크아웃 |
| `svn update` | 최신 버전으로 업데이트 |
| `svn commit -m "message"` | 변경사항 커밋 |
| `svn add file` | 파일을 버전 관리에 추가 |
| `svn delete file` | 파일 삭제 |
| `svn diff` | 변경사항 비교 |
| `svn log` | 커밋 로그 조회 |
| `svn status` | 작업 디렉토리 상태 확인 |
| `svn revert file` | 변경사항 되돌리기 |
| `svn copy URL1 URL2 -m "msg"` | 브랜치/태그 생성 |
| `svn merge URL` | 브랜치 병합 |
| `svn info` | 저장소 정보 확인 |

## 브랜치 전략 (SVN)

### 기본 브랜치 전략

```
trunk/                    ← 메인 개발 (항상 빌드 가능한 상태 유지)
branches/
  feature-{기능명}/      ← 기능 개발 브랜치
  bugfix-{이슈번호}/     ← 버그 수정 브랜치
  release-{버전}/        ← 릴리즈 준비 브랜치
tags/
  v{major}.{minor}.{patch}/  ← 릴리즈 태그
```

### 브랜치 생성 및 작업

```bash
# trunk에서 기능 브랜치 생성
svn copy http://svn-server/svn/project/trunk \
         http://svn-server/svn/project/branches/feature-login \
         -m "feature: 로그인 기능 브랜치 생성"

# 브랜치 체크아웃
svn checkout http://svn-server/svn/project/branches/feature-login ./feature-login

# 브랜치에서 작업 후 커밋
svn commit -m "feat: 로그인 폼 구현"
```

### trunk로 병합

```bash
# trunk 작업 디렉토리에서 실행
cd ./trunk-checkout

# 브랜치의 변경사항을 trunk로 병합
svn merge http://svn-server/svn/project/branches/feature-login

# 충돌 해결 후 커밋
svn commit -m "merge: feature-login 브랜치 병합 Closes #45"
```

### 태그 생성 (릴리즈)

```bash
svn copy http://svn-server/svn/project/trunk \
         http://svn-server/svn/project/tags/v1.0.0 \
         -m "release: 버전 1.0.0 릴리즈"
```

## Git 사용 시 (eGovFrame 4.3+)

```bash
# Git 기본 형상관리 워크플로우

git clone http://git-server/project.git
cd project

# 기능 브랜치 생성
git checkout -b feature/login

# 작업 후 커밋
git add .
git commit -m "feat: 로그인 기능 구현 #123"

# 원격 저장소에 push
git push origin feature/login

# trunk(main)로 병합 (Pull Request/Merge Request 활용)
git checkout main
git merge feature/login
git push origin main
```

## Common Mistakes

| 실수 | 해결 |
|------|------|
| SVN Connector 미설치로 연결 실패 | SVNKit 또는 JavaHL connector 별도 설치 |
| 커밋 메시지 누락 | 이슈 번호 포함 메시지 작성 (예: `fix: 오류 수정 #42`) |
| trunk 직접 작업 | 기능 브랜치에서 작업 후 병합 |
| 바이너리 파일 충돌 | `svn:mime-type` 속성 설정 (이미지 등) |
| .classpath/.project 커밋 | `svn:ignore` 설정으로 Eclipse 빌드 파일 제외 |
| 대용량 파일 커밋 | 빌드 산출물(WAR, JAR, target/) 커밋 금지 |

## svn:ignore 설정 (Eclipse 빌드 파일 제외)

```bash
# Eclipse 프로젝트 파일 제외 설정
svn propset svn:ignore "
.classpath
.project
.settings
target
bin
" .

# 확인
svn propget svn:ignore .
```

## References

- 형상관리 공식 문서: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3:scm:configuration_management
- SVN Repositories View: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3:imp:server_connection:svn
- 클라이언트 사용: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev:scm:소스관리도구_클라이언트환경_사용
- Subversion 공식 문서: https://subversion.apache.org/docs/
- Subversive Eclipse: https://marketplace.eclipse.org/content/subversive-svn-team-provider

# Mobile IDE 가이드 (eGovFrame 4.3)

## 개요

eGovFrame 기반의 모바일 웹 애플리케이션 개발을 위한 Mobile IDE를 제공한다.  
Eclipse 기반의 Perspective, Menu, 모바일 표준 소스 코드 생성 마법사 등을 포함한다.

> **참고**: eGovFrame Mobile IDE는 모바일 **웹** 애플리케이션(HTML5/JavaScript 기반)을 지원하며, Android/iOS 네이티브 앱 개발과는 다르다.

---

## 1. Mobile IDE 구성 요소

| 구성 | 설명 |
|------|------|
| **Perspective** | eGovFrame Mobile 전용 퍼스펙티브 |
| **Menu** | 모바일 개발 전용 메뉴 (eGovFrame Perspective 활성화 시) |
| **New Mobile Project** | 모바일 프로젝트 생성 마법사 |
| **Mobile Template Project** | 기능이 포함된 템플릿 프로젝트 생성 |

---

## 2. eGovFrame Mobile Perspective 설정

### Perspective 변경 방법

1. Workbench 오른쪽 위의 **Open Perspective** 버튼 클릭
2. **Other...** 선택
3. **eGovFrame** Perspective 선택
4. **Open** 클릭

> 퍼스펙티브 변경 후 모바일용 메뉴가 보이지 않을 경우:  
> 퍼스펙티브 선택 아이콘에서 **우클릭 > Reset** 실행

---

## 3. eGovFrame Mobile Menu

eGovFrame Perspective 활성화 시 메뉴 표시줄에 나타나는 모바일 관련 메뉴:

| 구분 | 메뉴 | 설명 |
|------|------|------|
| Start | New Mobile Project | 예제 포함 / 미포함 모바일 프로젝트 생성 마법사 실행 |
| Start | New Mobile Template Project | 모바일 템플릿 프로젝트 생성 마법사 실행 |

---

## 4. New Mobile Project 생성

### 마법사 실행

```
File > New > eGovFrame Mobile Project
또는
Ctrl+N → eGovFrame > eGovFrame Mobile Project → Next
```

### 프로젝트 유형

| 유형 | 설명 |
|------|------|
| **예제를 포함한 프로젝트** | UI 개발을 위한 기본적인 Web Application 설정 및 Controller, JSP, CSS, JavaScript 제공 |
| **예제를 포함하지 않은 프로젝트** | 모바일 웹 개발을 위한 기본적인 CSS, JavaScript만 제공 |

### 생성 옵션

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| Project Name | 프로젝트 이름 | (공백) |
| Maven Settings | Group Id, Artifact Id, Version | - |
| Target Runtime | 실행할 WAS 선택 | - |
| Dynamic Web Module Version | 웹 모듈 버전 | 3.1 |

---

## 5. Mobile Template Project 생성

기본적인 모바일 웹 기능을 포함한 템플릿 프로젝트를 생성한다.

### 마법사 실행

```
File > New > eGovFrame Mobile Template Project
(eGovFrame Perspective 내에서)
또는
Ctrl+N → eGovFrame > eGovFrame Mobile Template Project → Next
```

### 템플릿 유형 선택

| 템플릿 | 제공 기능 |
|--------|----------|
| **협업** | 게시판, 댓글, 스크랩, 일정, 주소록 관리 |
| **사용자 지원** | 뉴스, FAQ, Q&A, 상담, 사이트맵, 마이페이지, 용어사전, 행정전문용어사전, 추천사이트, 온라인메뉴얼, 모바일도움말, 모바일행사, 모바일약관, 모바일일지 관리 |

### 생성 단계

1. **템플릿 유형** 선택 → **Next**
2. **프로젝트 정보** 입력 (Project Name, Group Id 등) → **Finish**
3. 프로젝트 생성 후 **Target Runtime** 지정 (생성 시 미지정 시)
4. 서버 실행 후 홈페이지 접속 확인

---

## 6. 생성된 모바일 프로젝트 구조

```
{mobile-project}/
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── egovframework/
│   │   │       └── mobile/
│   │   │           ├── web/                  # Controller
│   │   │           ├── service/              # Service
│   │   │           ├── dao/                  # DAO
│   │   │           └── vo/                   # VO
│   │   ├── resources/
│   │   │   ├── mapper/                       # MyBatis Mapper
│   │   │   └── egovframework/
│   │   │       └── spring/
│   │   └── webapp/
│   │       ├── WEB-INF/
│   │       │   ├── jsp/
│   │       │   │   └── mobile/               # 모바일 JSP
│   │       │   └── web.xml
│   │       └── css/
│   │           └── egovframework/
│   │               └── mbl/                  # 모바일 CSS
│   │                   ├── com/
│   │                   └── mo/
└── pom.xml
```

---

## 7. 모바일 UI 프레임워크 (jQuery Mobile)

eGovFrame 모바일 템플릿은 **jQuery Mobile** 기반으로 UI를 구성한다.

### 기본 모바일 JSP 템플릿

```jsp
<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>eGovFrame Mobile</title>
    <!-- jQuery Mobile CSS -->
    <link rel="stylesheet"
          href="<c:url value='/css/egovframework/mbl/com/jquery.mobile-1.4.5.min.css'/>">
    <!-- jQuery -->
    <script src="<c:url value='/js/egovframework/mbl/com/jquery-1.11.2.min.js'/>"></script>
    <!-- jQuery Mobile JS -->
    <script src="<c:url value='/js/egovframework/mbl/com/jquery.mobile-1.4.5.min.js'/>"></script>
</head>
<body>
    <!-- jQuery Mobile Page -->
    <div data-role="page" id="mainPage">
        <div data-role="header" data-theme="b">
            <h1>eGovFrame Mobile</h1>
        </div>

        <div data-role="content">
            <ul data-role="listview" data-inset="true">
                <li><a href="<c:url value='/mobile/board/list'/>">게시판</a></li>
                <li><a href="<c:url value='/mobile/notice/list'/>">공지사항</a></li>
            </ul>
        </div>

        <div data-role="footer" data-position="fixed">
            <h4>Footer</h4>
        </div>
    </div>
</body>
</html>
```

---

## 8. 모바일 Controller 패턴

```java
package egovframework.mobile.web;

import javax.annotation.Resource;
import java.util.List;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import egovframework.mobile.service.MobileBoardService;
import egovframework.mobile.service.MobileBoardVO;

@Controller
@RequestMapping("/mobile/board/*")
public class MobileBoardController {

    @Resource(name = "mobileBoardService")
    private MobileBoardService mobileBoardService;

    @RequestMapping(value = "list", method = RequestMethod.GET)
    public String list(MobileBoardVO searchVO, Model model) throws Exception {
        // 모바일 뷰는 /WEB-INF/jsp/mobile/ 경로 사용
        model.addAttribute("resultList", mobileBoardService.selectBoardList(searchVO));
        return "mobile/board/boardList";  // mobile/ prefix 사용
    }
}
```

---

## 9. 모바일 개발 시 주의사항

| 항목 | 권장사항 |
|------|---------|
| 화면 크기 | `<meta name="viewport">` 반드시 설정 |
| 이미지 | 고해상도 디바이스용 2x 이미지 제공 |
| 터치 이벤트 | jQuery Mobile의 `tap`, `swipe` 이벤트 활용 |
| 네트워크 | 모바일 환경 고려, 불필요한 데이터 최소화 |
| 접근성 | ARIA 속성, 충분한 터치 타겟 크기(44px+) |
| 브라우저 | Android/iOS 기본 브라우저 크로스브라우저 테스트 |

---

## 참고

- Mobile IDE 공식 가이드: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.0:imp:editor:mobile_ide
- Mobile Template Project Wizard: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev2:imp:editor:mobile_create_template_project_wizard
- jQuery Mobile: https://jquerymobile.com

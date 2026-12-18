# WebFlow 편집기 가이드 (eGovFrame 4.3)

## 개요

eGovFrame IDE는 **Spring Web Flow** 설정 파일 작성을 위한 그래픽 WebFlow 편집기를 제공한다.  
WebFlow XML 설정에 대한 유효성 검사, Drag'n'Drop 편집, 자동 레이아웃, Side-by-side XML 편집 등의 기능을 지원한다.

---

## 1. Spring Web Flow 개념

Spring Web Flow(SWF)는 웹 애플리케이션 내 **페이지 흐름(flow)** 의 정의와 수행을 관리하는 Spring 컴포넌트이다.

### SWF 적합 사용 시나리오

- 여러 단계를 거치는 **마법사(Wizard) 형태** UI
- 쇼핑 카트, 예약 시스템, 다단계 폼 처리
- 상태 기반 탐색(stateful navigation)이 필요한 경우

### SWF 주요 개념

| 개념 | 설명 |
|------|------|
| **Flow** | 재사용 가능한 페이지 흐름의 단위 |
| **State** | Flow 내의 하나의 단계 (View State, Action State, Decision State, End State) |
| **Transition** | State 간 이동 조건 |
| **Flow Variable** | Flow 실행 중 유지되는 변수 |
| **FlowRegistry** | Flow XML을 등록/관리 |
| **FlowExecutor** | Flow를 실행하는 엔진 |

---

## 2. WebFlow 편집기 기능

| 기능 | 설명 |
|------|------|
| **그래픽 편집기** | Flow를 시각적 다이어그램으로 편집 |
| **Drag'n'Drop** | State, Transition을 마우스로 편집 |
| **유효성 검사** | 편집 중 실시간 문법 검증 |
| **자동 레이아웃** | Connection Routing 포함 자동 배치 |
| **내보내기** | JPG, BMP 형식으로 다이어그램 저장 |
| **Side-by-side 편집** | XML 에디터와 그래픽 편집기를 동시에 편집 |
| **Spring WebFlow 3 지원** | Preview Release 3 100% 지원 |

---

## 3. Spring Web Flow Definition 파일 생성

### 마법사 실행

```
File > New > Spring Web Flow Definition
(eGovFrame Perspective 내에서)
또는
Ctrl+N → Spring > Spring Web Flow Definition → Next
```

### 생성 단계

1. **파일 위치** 선택 (예: `src/main/webapp/WEB-INF/flows/`)
2. **파일명** 입력 (예: `booking-flow.xml`)
3. **Finish** 클릭

### 그래픽 편집기 열기

생성된 WebFlow XML 파일에서:
```
Project Explorer > 파일 우클릭 > Open Graphical Editor
```

---

## 4. Flow XML 기본 구조

```xml
<?xml version="1.0" encoding="UTF-8"?>
<flow xmlns="http://www.springframework.org/schema/webflow"
      xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
      xsi:schemaLocation="
          http://www.springframework.org/schema/webflow
          http://www.springframework.org/schema/webflow/spring-webflow.xsd">

    <!-- Flow 변수 선언 -->
    <var name="booking" class="egovframework.sample.booking.service.BookingVO"/>

    <!-- 시작 State -->
    <view-state id="enterBookingDetails" view="booking/bookingDetails">
        <transition on="proceed" to="reviewBooking"/>
        <transition on="cancel" to="bookingCancelled"/>
    </view-state>

    <!-- 검토 State -->
    <view-state id="reviewBooking" view="booking/bookingReview">
        <transition on="confirm" to="bookingConfirmed">
            <evaluate expression="bookingService.confirmBooking(booking)"/>
        </transition>
        <transition on="revise" to="enterBookingDetails"/>
        <transition on="cancel" to="bookingCancelled"/>
    </view-state>

    <!-- 완료 State (End State) -->
    <end-state id="bookingConfirmed" view="booking/bookingConfirmed"/>

    <!-- 취소 State (End State) -->
    <end-state id="bookingCancelled" view="booking/bookingCancelled"/>

</flow>
```

---

## 5. State 유형별 사용법

### View State

사용자에게 화면을 보여주는 State:

```xml
<view-state id="showForm" view="sample/form">
    <!-- 진입 시 액션 -->
    <on-entry>
        <evaluate expression="sampleService.loadData()" result="viewScope.data"/>
    </on-entry>
    <!-- 전환 조건 -->
    <transition on="submit" to="processForm">
        <evaluate expression="sampleService.validate(formBean)" result="viewScope.errors"/>
    </transition>
    <transition on="cancel" to="cancelled"/>
</view-state>
```

### Action State

화면 없이 비즈니스 로직을 처리하는 State:

```xml
<action-state id="processData">
    <evaluate expression="sampleService.process(requestParameters.id)"
              result="flowScope.result"/>
    <transition on="success" to="showResult"/>
    <transition on="error" to="showError"/>
</action-state>
```

### Decision State

조건에 따라 흐름을 분기하는 State:

```xml
<decision-state id="checkAuth">
    <if test="currentUser.isAuthenticated()"
        then="showContent"
        else="loginPage"/>
</decision-state>
```

### End State

Flow를 종료하는 State:

```xml
<!-- 흐름 종료 후 특정 뷰로 이동 -->
<end-state id="success" view="sample/success"/>

<!-- 외부 URL로 리다이렉트 -->
<end-state id="redirectToHome" view="externalRedirect:contextRelative:/home"/>
```

---

## 6. Spring MVC와 WebFlow 통합 설정

### applicationContext-webflow.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xmlns:webflow="http://www.springframework.org/schema/webflow-config"
    xsi:schemaLocation="
        http://www.springframework.org/schema/beans
        http://www.springframework.org/schema/beans/spring-beans.xsd
        http://www.springframework.org/schema/webflow-config
        http://www.springframework.org/schema/webflow-config/spring-webflow-config.xsd">

    <!-- FlowRegistry: Flow XML 파일 등록 -->
    <webflow:flow-registry id="flowRegistry"
                           flow-builder-services="flowBuilderServices"
                           base-path="/WEB-INF/flows">
        <!-- 특정 파일 등록 -->
        <webflow:flow-location path="/booking/booking-flow.xml" id="booking"/>
        <!-- 패턴으로 일괄 등록 -->
        <webflow:flow-location-pattern value="/**/*-flow.xml"/>
    </webflow:flow-registry>

    <!-- FlowExecutor: Flow 실행 엔진 -->
    <webflow:flow-executor id="flowExecutor" flow-registry="flowRegistry">
        <webflow:flow-execution-attributes>
            <!-- redirect-on-pause: POST-Redirect-GET 패턴 -->
            <webflow:redirect-on-pause value="false"/>
        </webflow:flow-execution-attributes>
        <webflow:flow-execution-repository max-executions="5"
                                           max-execution-snapshots="30"/>
    </webflow:flow-executor>

    <!-- Flow Builder Services -->
    <webflow:flow-builder-services id="flowBuilderServices"
                                   view-factory-creator="mvcViewFactoryCreator"
                                   development="true"/>

    <!-- MVC View Factory (JSP/Tiles 연동) -->
    <bean id="mvcViewFactoryCreator"
          class="org.springframework.webflow.mvc.builder.MvcViewFactoryCreator">
        <property name="viewResolvers">
            <list>
                <ref bean="viewResolver"/>
            </list>
        </property>
    </bean>

</beans>
```

### dispatcher-servlet.xml에 WebFlow 핸들러 추가

```xml
<!-- Spring MVC + WebFlow 통합 -->
<bean class="org.springframework.webflow.mvc.servlet.FlowHandlerMapping">
    <property name="order" value="0"/>
    <property name="flowRegistry" ref="flowRegistry"/>
</bean>

<bean class="org.springframework.webflow.mvc.servlet.FlowHandlerAdapter">
    <property name="flowExecutor" ref="flowExecutor"/>
</bean>
```

---

## 7. Flow 내 데이터 범위(Scope)

| 범위 | 설명 | 사용법 |
|------|------|--------|
| `flowScope` | Flow 전체 실행 기간 유지 | `flowScope.data = value` |
| `viewScope` | 현재 View State에서만 유지 | `viewScope.data = value` |
| `requestScope` | 단일 요청에서만 유지 | `requestScope.data = value` |
| `conversationScope` | 부모-자식 Flow 간 공유 | `conversationScope.data = value` |
| `flashScope` | 다음 요청까지만 유지 | `flashScope.message = value` |

---

## 8. pom.xml 의존성

```xml
<!-- Spring Web Flow -->
<dependency>
    <groupId>org.springframework.webflow</groupId>
    <artifactId>spring-webflow</artifactId>
    <version>2.5.1.RELEASE</version>
</dependency>

<!-- Spring JS (클라이언트 측 지원) -->
<dependency>
    <groupId>org.springframework.webflow</groupId>
    <artifactId>spring-js</artifactId>
    <version>2.5.1.RELEASE</version>
</dependency>
```

---

## 9. WebFlow 사용 시 주의사항

| 주의사항 | 설명 |
|---------|------|
| URL 패턴 | Flow URL은 `?execution=e1s1` 형태의 토큰 포함 |
| 뒤로가기 | 브라우저 뒤로가기 버튼은 Flow 상태와 불일치 가능 |
| 세션 관리 | Flow Execution은 세션에 저장 → 세션 관리 필요 |
| 멱등성 | Refresh 시 중복 실행 방지 처리 필요 |
| 개발 모드 | `development="true"` 설정 시 Flow 변경 핫 리로드 |

---

## 참고

- WebFlow Editor 공식 가이드: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev2:imp:editor:webflow_editor
- Spring Web Flow 설정: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:rte2:bsl:setting_system
- Spring Web Flow 공식 문서: https://docs.spring.io/spring-webflow/docs/current/reference/html/

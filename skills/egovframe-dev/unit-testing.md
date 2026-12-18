# eGovFrame 단위테스트 가이드

## 개요
전자정부 표준프레임워크 기반 Java 프로젝트의 JUnit 단위테스트 작성 가이드

## 테스트 환경 설정

### 의존성 추가 (pom.xml)

```xml
<!-- Test Dependencies -->
<dependency>
    <groupId>junit</groupId>
    <artifactId>junit</artifactId>
    <version>4.13.2</version>
    <scope>test</scope>
</dependency>

<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-test</artifactId>
    <version>5.3.37</version>
    <scope>test</scope>
</dependency>

<dependency>
    <groupId>org.mockito</groupId>
    <artifactId>mockito-core</artifactId>
    <version>5.5.0</version>
    <scope>test</scope>
</dependency>

<dependency>
    <groupId>org.mockito</groupId>
    <artifactId>mockito-junit-jupiter</artifactId>
    <version>5.5.0</version>
    <scope>test</scope>
</dependency>

<!-- DB 테스트 -->
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-jdbc</artifactId>
    <version>5.3.37</version>
    <scope>test</scope>
</dependency>

<dependency>
    <groupId>com.h2database</groupId>
    <artifactId>h2</artifactId>
    <version>2.2.224</version>
    <scope>test</scope>
</dependency>
```

### 테스트 설정 파일

#### test-context.xml (src/test/resources/)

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
    
    <!-- H2 In-Memory Database -->
    <bean id="dataSource" class="org.springframework.jdbc.datasource.embedded.EmbeddedDatabaseBuilder">
        <bean class="org.springframework.jdbc.datasource.embedded.EmbeddedDatabaseH2">
            <constructor-arg name="mode" value="EMBEDDED"/>
        </bean>
    </bean>
    
    <!-- SqlSessionFactory for MyBatis -->
    <bean id="sqlSessionFactory" class="org.mybatis.spring.SqlSessionFactoryBean">
        <property name="dataSource" ref="dataSource"/>
        <property name="mapperLocations" value="classpath*:mapper/**/*Mapper.xml"/>
    </bean>
    
    <bean id="sqlSessionTemplate" class="org.mybatis.spring.SqlSessionTemplate">
        <constructor-arg name="sqlSessionFactory" ref="sqlSessionFactory"/>
    </bean>
    
    <!-- Transaction Manager -->
    <bean id="transactionManager" class="org.springframework.jdbc.datasource.DataSourceTransactionManager">
        <property name="dataSource" ref="dataSource"/>
    </bean>
    
    <tx:annotation-driven transaction-manager="transactionManager"/>
</beans>
```

## JUnit 테스트 패턴

### 1. 기본 JUnit 4 테스트

```java
package egovframework.example.sample.service;

import static org.junit.Assert.*;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.test.context.ContextConfiguration;
import org.springframework.test.context.junit4.SpringJUnit4ClassRunner;

@RunWith(SpringJUnit4ClassRunner.class)
@ContextConfiguration(locations = {
    "classpath*:egovframework/spring/test/context-*.xml"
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
        // Given - 준비
        // When - 실행
        List<SampleVO> result = sampleService.selectSampleList();
        
        // Then - 검증
        assertNotNull("결과가 null이 아니어야 합니다", result);
    }
    
    @Test
    public void testInsertSample() throws Exception {
        // When
        sampleService.insertSample(testVO);
        
        // Then
        assertNotNull("ID가 생성되어야 합니다", testVO.getId());
    }
    
    @Test
    public void testSelectSample() throws Exception {
        // Given
        sampleService.insertSample(testVO);
        
        // When
        SampleVO result = sampleService.selectSample(testVO.getId());
        
        // Then
        assertNotNull(result);
        assertEquals(testVO.getName(), result.getName());
    }
    
    @Test
    public void testUpdateSample() throws Exception {
        // Given
        sampleService.insertSample(testVO);
        testVO.setName("Updated Name");
        
        // When
        sampleService.updateSample(testVO);
        
        // Then
        SampleVO result = sampleService.selectSample(testVO.getId());
        assertEquals("Updated Name", result.getName());
    }
    
    @Test
    public void testDeleteSample() throws Exception {
        // Given
        sampleService.insertSample(testVO);
        
        // When
        sampleService.deleteSample(testVO.getId());
        
        // Then
        SampleVO result = sampleService.selectSample(testVO.getId());
        assertNull(result);
    }
}
```

### 2. Mockito 기반 Mock 테스트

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
import org.mockito.junit.MockitoJUnitRunner;

@RunWith(MockitoJUnitRunner.class)
public class SampleServiceMockTest {
    
    @Mock
    private SampleDAO sampleDAO;
    
    @InjectMocks
    private SampleServiceImpl sampleService;
    
    private SampleVO testVO;
    
    @Before
    public void setUp() {
        testVO = new SampleVO();
        testVO.setId("TEST_001");
        testVO.setName("Test Name");
        testVO.setDescription("Test Description");
    }
    
    @Test
    public void testSelectSampleList_Success() throws Exception {
        // Given
        List<SampleVO> mockList = new ArrayList<>();
        mockList.add(testVO);
        when(sampleDAO.selectSampleList()).thenReturn(mockList);
        
        // When
        List<SampleVO> result = sampleService.selectSampleList();
        
        // Then
        assertNotNull(result);
        assertEquals(1, result.size());
        assertEquals("Test Name", result.get(0).getName());
        verify(sampleDAO, times(1)).selectSampleList();
    }
    
    @Test
    public void testSelectSample_Success() throws Exception {
        // Given
        when(sampleDAO.selectSample("TEST_001")).thenReturn(testVO);
        
        // When
        SampleVO result = sampleService.selectSample("TEST_001");
        
        // Then
        assertNotNull(result);
        assertEquals("TEST_001", result.getId());
        verify(sampleDAO, times(1)).selectSample("TEST_001");
    }
    
    @Test
    public void testSelectSample_NotFound() throws Exception {
        // Given
        when(sampleDAO.selectSample("NOT_EXIST")).thenReturn(null);
        
        // When
        SampleVO result = sampleService.selectSample("NOT_EXIST");
        
        // Then
        assertNull(result);
    }
    
    @Test
    public void testInsertSample_Success() throws Exception {
        // Given
        doNothing().when(sampleDAO).insertSample(any(SampleVO.class));
        
        // When
        sampleService.insertSample(testVO);
        
        // Then
        verify(sampleDAO, times(1)).insertSample(testVO);
    }
    
    @Test(expected = Exception.class)
    public void testInsertSample_Fail_WhenNameIsNull() throws Exception {
        // Given
        testVO.setName(null);
        
        // When
        sampleService.insertSample(testVO);
        
        // Then - Exception 발생 예상
    }
    
    @Test
    public void testUpdateSample_Success() throws Exception {
        // Given
        when(sampleDAO.updateSample(testVO)).thenReturn(1);
        
        // When
        int result = sampleService.updateSample(testVO);
        
        // Then
        assertEquals(1, result);
        verify(sampleDAO, times(1)).updateSample(testVO);
    }
    
    @Test
    public void testDeleteSample_Success() throws Exception {
        // Given
        when(sampleDAO.deleteSample("TEST_001")).thenReturn(1);
        
        // When
        int result = sampleService.deleteSample("TEST_001");
        
        // Then
        assertEquals(1, result);
        verify(sampleDAO, times(1)).deleteSample("TEST_001");
    }
}
```

### 3. Spring MVC 테스트

```java
package egovframework.example.sample.web;

import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.test.context.ContextConfiguration;
import org.springframework.test.context.junit4.SpringJUnit4ClassRunner;
import org.springframework.test.context.web.WebAppConfiguration;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;
import org.springframework.web.context.WebApplicationContext;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
import static org.mockito.Mockito.*;

@RunWith(SpringJUnit4ClassRunner.class)
@WebAppConfiguration
@ContextConfiguration(locations = {
    "classpath*:egovframework/spring/test/context-*.xml",
    "file:src/main/webapp/WEB-INF/spring/egovframework/dispatcher-servlet.xml"
})
public class SampleControllerTest {
    
    @Autowired
    private WebApplicationContext context;
    
    private MockMvc mockMvc;
    
    @Mock
    private SampleService sampleService;
    
    @Before
    public void setUp() {
        mockMvc = MockMvcBuilders.webAppContextSetup(context).build();
    }
    
    @Test
    public void testList() throws Exception {
        // Given
        List<SampleVO> mockList = new ArrayList<>();
        when(sampleService.selectSampleList()).thenReturn(mockList);
        
        // When & Then
        mockMvc.perform(get("/sample/list"))
            .andExpect(status().isOk())
            .andExpect(view().name("sample/list"))
            .andExpect(model().attributeExists("resultList"));
    }
    
    @Test
    public void testView() throws Exception {
        // Given
        SampleVO mockVO = new SampleVO();
        mockVO.setId("TEST_001");
        when(sampleService.selectSample("TEST_001")).thenReturn(mockVO);
        
        // When & Then
        mockMvc.perform(get("/sample/view")
                .param("id", "TEST_001"))
            .andExpect(status().isOk())
            .andExpect(view().name("sample/view"))
            .andExpect(model().attributeExists("result"));
    }
}
```

### 4. REST API 테스트

```java
package egovframework.example.sample.api;

import org.junit.Test;
import org.junit.runner.RunWith;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.http.MediaType;
import org.springframework.test.context.junit4.SpringRunner;
import org.springframework.test.web.servlet.MockMvc;

import static org.mockito.BDDMockito.given;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@RunWith(SpringRunner.class)
@SpringBootTest
@AutoConfigureMockMvc
public class SampleRestControllerTest {
    
    @Autowired
    private MockMvc mockMvc;
    
    @MockBean
    private SampleService sampleService;
    
    @Test
    public void testGetSample_Success() throws Exception {
        // Given
        SampleVO mockVO = new SampleVO();
        mockVO.setId("TEST_001");
        mockVO.setName("Test");
        given(sampleService.selectSample("TEST_001")).willReturn(mockVO);
        
        // When & Then
        mockMvc.perform(get("/api/sample/TEST_001")
                .accept(MediaType.APPLICATION_JSON))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.id").value("TEST_001"))
            .andExpect(jsonPath("$.name").value("Test"));
    }
}
```

## Assert 메서드 정리

| 메서드 | 설명 |
|--------|------|
| assertEquals(a, b) | a와 b가 같은지 검증 |
| assertNotEquals(a, b) | a와 b가 다른지 검증 |
| assertNull(obj) | obj가 null인지 검증 |
| assertNotNull(obj) | obj가 null이 아닌지 검증 |
| assertTrue(cond) | cond가 true인지 검증 |
| assertFalse(cond) | cond가 false인지 검증 |
| assertSame(a, b) | a와 b가 같은 객체인지 검증 |
| assertArrayEquals(a, b) | 배열 a와 b가 같은지 검증 |
| assertThrows(() -> {}, Exception.class) | 예외 발생 검증 |

## 테스트 실행

### 이클립스에서 실행

```
1. 테스트 클래스 우클릭 > Run As > JUnit Test
2. 또는 Ctrl + F11
```

### Maven으로 실행

```bash
# 전체 테스트
mvn test

# 특정 테스트 클래스
mvn test -Dtest=SampleServiceTest

# 특정 테스트 메서드
mvn test -Dtest=SampleServiceTest#testSelectSampleList

# 테스트 스킵
mvn clean package -DskipTests
```

### 테스트 결과 확인

```bash
# 테스트 리포트 생성
mvn test-reports

# 커버리지 리포트
mvn test jacoco:report
```

## Best Practices

1. **AAA 패턴 적용**: Arrange (준비) → Act (실행) → Assert (검증)
2. **테스트 메서드 명명**: `test[메서드명]_[시나리오]_[예상결과]`
3. **단위 테스트**: 외부 의존성(Mock)을 사용하여 독립적으로 테스트
4. **통합 테스트**: Spring 컨텍스트를 로드하여 실제 의존성 사용
5. **테스트 데이터**: @Before에서 공통 데이터 준비
6. **명확한 assertion**: assert메시지로 실패 원인 파악 용이하게
7. **테스트 커버리지**: 핵심 비즈니스 로직 위주 (70% 이상 권장)

## 문제 해결

| 문제 | 해결 방법 |
|------|----------|
| Spring 컨텍스트 로드 실패 | @ContextConfiguration 경로 확인 |
| Mock 객체 null | @RunWith(MockitoJUnitRunner.class) 확인 |
| 테스트 데이터 충돌 | @DirtiesContext 또는 테스트별 데이터 분리 |
| H2 DB 오류 | H2 의존성 버전 확인, MODE 설정 확인 |

## 다음 단계

- [보안 분석](security-analysis.md) - SpotBugs 활용
- [빌드/배포](build-deploy.md)

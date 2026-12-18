# eGovFrame MyBatis 매퍼 가이드

## 개요
전자정부 표준프레임워크 기반 프로젝트의 MyBatis 매퍼 XML 작성 가이드

## MyBatis 설정

### pom.xml 의존성

```xml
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
```

### Spring 설정 (applicationContext.xml)

```xml
<!-- DataSource -->
<bean id="dataSource" class="com.zaxxer.hikari.HikariDataSource">
    <property name="driverClassName" value="oracle.jdbc.OracleDriver"/>
    <property name="jdbcUrl" value="jdbc:oracle:thin:@localhost:1521:xe"/>
    <property name="username" value="sample"/>
    <property name="password" value="sample"/>
</bean>

<!-- SqlSessionFactory -->
<bean id="sqlSessionFactory" class="org.mybatis.spring.SqlSessionFactoryBean">
    <property name="dataSource" ref="dataSource"/>
    <property name="mapperLocations" value="classpath*:mapper/**/*.xml"/>
    <property name="configLocation" value="classpath:mybatis-config.xml"/>
</bean>

<!-- SqlSessionTemplate -->
<bean id="sqlSessionTemplate" class="org.mybatis.spring.SqlSessionTemplate">
    <constructor-arg name="sqlSessionFactory" ref="sqlSessionFactory"/>
</bean>
```

### mybatis-config.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE configuration PUBLIC "-//mybatis.org//DTD Config 3.0//EN"
    "http://mybatis.org/dtd/mybatis-3-config.dtd">

<configuration>
    <settings>
        <!-- 실행 시 SQL 출력 (개발용) -->
        <setting name="logImpl" value="SLF4J"/>
        
        <!-- camelCase 자동 매핑 -->
        <setting name="mapUnderscoreToCamelCase" value="true"/>
        
        <!-- NULL 조회 시 예외 발생 방지 -->
        <setting name="jdbcTypeForNull" value="NULL"/>
        
        <!-- 쿼리 타임아웃 (초) -->
        <setting name="defaultStatementTimeout" value="30"/>
        
        <!-- 결과맵 자동 감지 -->
        <setting name="autoMappingBehavior" value="PARTIAL"/>
    </settings>
    
    <typeAliases>
        <package name="egovframework.example.sample.service"/>
    </typeAliases>
</configuration>
```

## 매퍼 XML 구조

### 기본 구조

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE mapper PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN" 
    "http://mybatis.org/dtd/mybatis-3-mapper.dtd">

<mapper namespace="sampleDAO">

    <!-- 결과맵 정의 -->
    <resultMap id="sampleResult" type="SampleVO">
        <id property="id" column="ID"/>
        <result property="name" column="NAME"/>
        <result property="description" column="DESCRIPTION"/>
        <result property="regDate" column="REG_DATE"/>
        <result property="updateDate" column="UPDATE_DATE"/>
    </resultMap>

    <!-- SELECT -->
    <select id="selectSample" parameterType="String" resultMap="sampleResult">
        SELECT ID, NAME, DESCRIPTION, REG_DATE, UPDATE_DATE
        FROM SAMPLE
        WHERE ID = #{id}
    </select>

    <!-- INSERT -->
    <insert id="insertSample" parameterType="SampleVO">
        INSERT INTO SAMPLE (ID, NAME, DESCRIPTION, REG_DATE)
        VALUES (#{id}, #{name}, #{description}, SYSDATE)
    </insert>

    <!-- UPDATE -->
    <update id="updateSample" parameterType="SampleVO">
        UPDATE SAMPLE
        SET NAME = #{name}, 
            DESCRIPTION = #{description}, 
            UPDATE_DATE = SYSDATE
        WHERE ID = #{id}
    </update>

    <!-- DELETE -->
    <delete id="deleteSample" parameterType="String">
        DELETE FROM SAMPLE WHERE ID = #{id}
    </delete>

</mapper>
```

## 주요 태그 활용

### 1. SELECT - 동적 WHERE 조건

```xml
<select id="selectSampleList" parameterType="SampleVO" resultMap="sampleResult">
    SELECT ID, NAME, DESCRIPTION, REG_DATE
    FROM SAMPLE
    WHERE 1=1
    <if test="searchCondition != null and searchCondition != ''">
        <choose>
            <when test="searchCondition == 'name'">
                AND NAME LIKE '%' || #{searchKeyword} || '%'
            </when>
            <when test="searchCondition == 'description'">
                AND DESCRIPTION LIKE '%' || #{searchKeyword} || '%'
            </when>
            <otherwise>
                AND (NAME LIKE '%' || #{searchKeyword} || '%' 
                     OR DESCRIPTION LIKE '%' || #{searchKeyword} || '%')
            </otherwise>
        </choose>
    </if>
    ORDER BY REG_DATE DESC
</select>
```

### 2. INSERT - 시퀀스 사용

```xml
<insert id="insertSample" parameterType="SampleVO">
    <selectKey keyProperty="id" resultType="String" order="BEFORE">
        SELECT 'SAMPLE_' || LPAD(SEQ_SAMPLE.NEXTVAL, 6, '0') FROM DUAL
    </selectKey>
    INSERT INTO SAMPLE (ID, NAME, DESCRIPTION, REG_DATE)
    VALUES (#{id}, #{name}, #{description}, SYSDATE)
</insert>
```

### 3. foreach - 반복 처리

```xml
<!-- 여러 ID로 조회 -->
<select id="selectSampleListByIds" resultMap="sampleResult">
    SELECT ID, NAME, DESCRIPTION, REG_DATE
    FROM SAMPLE
    WHERE ID IN
    <foreach collection="idList" item="id" open="(" separator="," close=")">
        #{id}
    </foreach>
    ORDER BY REG_DATE DESC
</select>

<!-- 벌크 INSERT -->
<insert id="insertSampleList" parameterType="list">
    INSERT ALL
    <foreach collection="list" item="vo">
        INTO SAMPLE (ID, NAME, DESCRIPTION, REG_DATE)
        VALUES (#{vo.id}, #{vo.name}, #{vo.description}, SYSDATE)
    </foreach>
    SELECT * FROM DUAL
</insert>

<!-- SET 절에서의 foreach -->
<update id="updateSampleList">
    <foreach collection="list" item="vo" separator=";">
        UPDATE SAMPLE
        SET NAME = #{vo.name}
        WHERE ID = #{vo.id}
    </foreach>
</update>
```

### 4. trim - 커스텀 WHERE/SET

```xml
<!-- prefixOverrides로 AND/OR 자동 처리 -->
<select id="selectSampleList" parameterType="SampleVO" resultMap="sampleResult">
    SELECT ID, NAME, DESCRIPTION, REG_DATE
    FROM SAMPLE
    <trim prefix="WHERE" prefixOverrides="AND|OR">
        <if test="name != null and name != ''">
            AND NAME = #{name}
        </if>
        <if test="description != null and description != ''">
            AND DESCRIPTION = #{description}
        </if>
    </trim>
</select>

<!-- UPDATE SET 절 -->
<update id="updateSample" parameterType="SampleVO">
    UPDATE SAMPLE
    <trim prefix="SET" suffixOverrides=",">
        <if test="name != null and name != ''">
            NAME = #{name},
        </if>
        <if test="description != null and description != ''">
            DESCRIPTION = #{description},
        </if>
    </trim>
    WHERE ID = #{id}
</update>
```

### 5. SQL 조각 (재사용)

```xml
<!-- 공통 SQL 조각 -->
<sql id="sampleColumns">
    ID, NAME, DESCRIPTION, REG_DATE, UPDATE_DATE
</sql>

<sql id="sampleWhere">
    <where>
        <if test="searchKeyword != null and searchKeyword != ''">
            <bind name="keywordPattern" value="'%' + _parameter.getSearchKeyword() + '%'"/>
            AND (NAME LIKE #{keywordPattern} OR DESCRIPTION LIKE #{keywordPattern})
        </if>
    </where>
</sql>

<!-- 사용 -->
<select id="selectSampleList" parameterType="SampleVO" resultMap="sampleResult">
    SELECT <include refid="sampleColumns"/>
    FROM SAMPLE
    <include refid="sampleWhere"/>
    ORDER BY REG_DATE DESC
</select>
```

### 6. JOIN 결과 매핑

```xml
<!-- ResultMap with Association (1:1 관계) -->
<resultMap id="detailResult" type="SampleDetailVO">
    <id property="id" column="ID"/>
    <result property="name" column="NAME"/>
    <result property="categoryName" column="CATEGORY_NAME"/>
    <association property="writer" javaType="UserVO">
        <id property="userId" column="USER_ID"/>
        <result property="userName" column="USER_NAME"/>
        <result property="email" column="EMAIL"/>
    </association>
</resultMap>

<select id="selectSampleDetail" parameterType="String" resultMap="detailResult">
    SELECT S.ID, S.NAME, S.DESCRIPTION,
           C.CATEGORY_NAME,
           U.USER_ID, U.USER_NAME, U.EMAIL
    FROM SAMPLE S
    LEFT JOIN CATEGORY C ON S.CATEGORY_ID = C.ID
    LEFT JOIN USER U ON S.WRITER_ID = U.USER_ID
    WHERE S.ID = #{id}
</select>

<!-- ResultMap with Collection (1:N 관계) -->
<resultMap id="sampleWithCommentsResult" type="SampleWithCommentsVO">
    <id property="id" column="ID"/>
    <result property="name" column="NAME"/>
    <collection property="commentList" ofType="CommentVO">
        <id property="commentId" column="COMMENT_ID"/>
        <result property="content" column="COMMENT_CONTENT"/>
        <result property="regDate" column="COMMENT_REG_DATE"/>
    </collection>
</resultMap>
```

## DAO 클래스 작성

### EgovAbstractDAO 상속

```java
package egovframework.example.sample.dao;

import egovframework.rte.psl.dataaccess.util.EgovMap;
import org.springframework.stereotype.Repository;

@Repository
public class SampleDAO extends EgovAbstractDAO {
    
    public List<SampleVO> selectSampleList(SampleVO vo) {
        return list("sampleDAO.selectSampleList", vo);
    }
    
    public SampleVO selectSample(String id) {
        return (SampleVO) select("sampleDAO.selectSample", id);
    }
    
    public int selectSampleListTotCnt(SampleVO vo) {
        return (Integer) select("sampleDAO.selectSampleListTotCnt", vo);
    }
    
    public void insertSample(SampleVO vo) {
        insert("sampleDAO.insertSample", vo);
    }
    
    public int updateSample(SampleVO vo) {
        return update("sampleDAO.updateSample", vo);
    }
    
    public int deleteSample(String id) {
        return delete("sampleDAO.deleteSample", id);
    }
    
    // EgovMap 사용 (동적 컬럼)
    public List<EgovMap> selectSampleListForExcel(SampleVO vo) {
        return list("sampleDAO.selectSampleListForExcel", vo);
    }
}
```

### 직접 SqlSessionTemplate 사용

```java
@Repository
public class SampleDAO {
    
    @Autowired
    private SqlSessionTemplate sqlSession;
    
    public List<SampleVO> selectSampleList(SampleVO vo) {
        return sqlSession.selectList("sampleDAO.selectSampleList", vo);
    }
    
    public SampleVO selectSample(String id) {
        return sqlSession.selectOne("sampleDAO.selectSample", id);
    }
    
    public void insertSample(SampleVO vo) {
        sqlSession.insert("sampleDAO.insertSample", vo);
    }
    
    public int updateSample(SampleVO vo) {
        return sqlSession.update("sampleDAO.updateSample", vo);
    }
    
    public int deleteSample(String id) {
        return sqlSession.delete("sampleDAO.deleteSample", id);
    }
}
```

## TypeHandler 활용

### 커스텀 TypeHandler

```java
package egovframework.example.sample.handler;

import org.apache.ibatis.type.BaseTypeHandler;
import org.apache.ibatis.type.JdbcType;
import org.apache.ibatis.type.MappedJdbcTypes;
import org.apache.ibatis.type.MappedTypes;

import java.sql.CallableStatement;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

@MappedTypes(List.class)
@MappedJdbcTypes(JdbcType.VARCHAR)
public class StringListTypeHandler extends BaseTypeHandler<List<String>> {
    
    private static final String DELIMITER = ",";
    
    @Override
    public void setNonNullParameter(PreparedStatement ps, int i, 
            List<String> parameter, JdbcType jdbcType) throws SQLException {
        ps.setString(i, String.join(DELIMITER, parameter));
    }
    
    @Override
    public List<String> getNullableResult(ResultSet rs, String columnName) 
            throws SQLException {
        return parseStringToList(rs.getString(columnName));
    }
    
    @Override
    public List<String> getNullableResult(ResultSet rs, int columnIndex) 
            throws SQLException {
        return parseStringToList(rs.getString(columnIndex));
    }
    
    @Override
    public List<String> getNullableResult(CallableStatement cs, int columnIndex) 
            throws SQLException {
        return parseStringToList(cs.getString(columnIndex));
    }
    
    private List<String> parseStringToList(String str) {
        if (str == null || str.isEmpty()) {
            return new ArrayList<>();
        }
        return Arrays.asList(str.split(DELIMITER));
    }
}
```

### TypeHandler 등록

```xml
<!-- mybatis-config.xml -->
<typeHandlers>
    <package name="egovframework.example.sample.handler"/>
</typeHandlers>
```

## 페이지네이션

### VO에 페이징 정보 추가

```java
@Getter
@Setter
public class SampleVO {
    private String id;
    private String name;
    private String description;
    
    // 페이징
    private int pageIndex = 1;
    private int pageUnit = 10;
    private int pageSize = 10;
    
    public int getFirstIndex() {
        return (pageIndex - 1) * pageUnit;
    }
}
```

### Mapper에서 페이징 (Oracle ROWNUM 방식)

```xml
<select id="selectSampleList" parameterType="SampleVO" resultMap="sampleResult">
    SELECT * FROM (
        SELECT ROWNUM RNUM, A.* FROM (
            SELECT ID, NAME, DESCRIPTION, REG_DATE
            FROM SAMPLE
            WHERE 1=1
            <if test="searchKeyword != null and searchKeyword != ''">
                AND NAME LIKE '%' || #{searchKeyword} || '%'
            </if>
            ORDER BY REG_DATE DESC
        ) A WHERE ROWNUM &lt;= #{pageIndex} * #{pageUnit}
    ) WHERE RNUM &gt; #{firstIndex}
</select>

<select id="selectSampleListTotCnt" parameterType="SampleVO" resultType="int">
    SELECT COUNT(*) FROM SAMPLE
    WHERE 1=1
    <if test="searchKeyword != null and searchKeyword != ''">
        AND NAME LIKE '%' || #{searchKeyword} || '%'
    </if>
</select>
```

## 디버깅 및 로그

### SQL 확인 방법

```xml
<!-- pom.xml: log4jdbc 추가 -->
<dependency>
    <groupId>org.bgee.log4jdbc-log4j2</groupId>
    <artifactId>log4jdbc-log4j2-jdbc4</artifactId>
    <version>1.16</version>
</dependency>
```

```properties
# log4jdbc.log4j2.properties
log4j.logger.jdbc.sqlonly=DEBUG
log4j.logger.jdbc.sqltiming=DEBUG
log4j.logger.jdbc.audit=INFO
log4j.logger.jdbc.resultset=INFO
log4j.logger.jdbc.connection=INFO
```

## Best Practices

1. **resultMap 사용**: 컬럼명이 camelCase와 일치하면 생략 가능하지만, 명시적 resultMap 권장
2. **WHERE 1=1 패턴**: 동적 조건 시 유용 (또는 `<where>` 태그 사용)
3. **`<choose>`**: if/else if/else 구조의 복잡한 조건문에 활용
4. **`<foreach>`**: IN 절, 벌크 연산에 사용
5. **`<sql>`/`<include>`**: 중복 코드 제거 및 재사용
6. **`<bind>`**: LIKE 검색 시 유연한 패턴 구성
7. **인덱스**: WHERE 절에 사용되는 컬럼에 인덱스 생성
8. **LIKE 와일드카드**: 파라미터로 전달 시 `<bind>` 활용 권장

## 문제 해결

| 문제 | 해결 방법 |
|------|----------|
| 컬럼명 불일치 | resultMap에 column 속성 명시적 지정 |
| NULL 처리 오류 | `jdbcTypeForNull` 설정 또는 `#{prop, jdbcType=NULL}` |
| 인코딩 오류 (한글/특수문자) | UTF-8 인코딩 확인 (XML 선언 및 DB 설정) |
| 시퀀스 미생성 | `<selectKey>`에서 `order="BEFORE"` 확인 |
| N+1 문제 | JOIN 또는 batch 조회 사용 |
| 동적 SQL 조건 오류 | `test` 속성 내 문자열 비교 시 `'value'` (작은따옴표) 사용 |

## 다음 단계

- [단위테스트](unit-testing.md) - Mapper 테스트
- [프로젝트 설정](project-setup.md) - 전체 프로젝트 구성

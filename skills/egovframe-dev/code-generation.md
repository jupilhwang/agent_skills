# 코드 생성 가이드 (eGovFrame 4.3)

## 개요

eGovFrame IDE는 **Code Generation** 도구를 제공하여 반복적인 CRUD 코드를 자동으로 생성한다.  
템플릿 기반 Code Gen과 모델 기반 Code Gen 두 가지 방식을 지원한다.

---

## 1. Code Generation 도구 개요

| 도구 | 설명 |
|------|------|
| **템플릿 기반 Code Gen** | 미리 정의된 템플릿을 사용하여 소스 코드 자동 생성 |
| **모델 기반 Code Gen** | ERD/UML 모델로부터 소스 코드 자동 생성 |

### 생성 가능한 파일

- Controller (.java)
- Service Interface (.java)
- Service Impl (.java)
- DAO (.java)
- VO/DTO (.java)
- MyBatis Mapper XML (.xml)
- JSP View (.jsp)
- Spring XML 설정 파일

---

## 2. 템플릿 기반 Code Gen

### 마법사 실행

```
eGovFrame 메뉴 > Implementation > Code Generation
또는
프로젝트 우클릭 > eGovFrame > Code Generation
```

### 생성 단계

**Step 1**: 템플릿 선택
- CRUD 기본 템플릿
- 게시판 템플릿
- 사용자 정의 템플릿

**Step 2**: 프로젝트 정보 입력

| 항목 | 설명 | 예시 |
|------|------|------|
| Base Package | 기본 패키지 | `egovframework.example` |
| Module Name | 모듈명 (PascalCase) | `Board` |
| Table Name | DB 테이블명 | `TB_BOARD` |
| Author | 작성자 | `홍길동` |

**Step 3**: 컬럼 정보 입력 또는 DB 연결로 자동 가져오기

**Step 4**: **Generate** 클릭

---

## 3. 생성 코드 예시 (CRUD 템플릿)

### Controller 생성 예시

```java
/**
 * 게시판 Controller
 * @author 홍길동
 * @since 2026.03.01
 */
@Controller
@RequestMapping("/board/*")
public class BoardController {

    @Autowired
    private BoardService boardService;

    /**
     * 게시판 목록 조회
     */
    @RequestMapping(value = "list", method = RequestMethod.GET)
    public String selectBoardList(
            @ModelAttribute("searchVO") BoardVO searchVO,
            Model model) throws Exception {

        PaginationInfo paginationInfo = new PaginationInfo();
        paginationInfo.setCurrentPageNo(searchVO.getPageIndex());
        paginationInfo.setRecordCountPerPage(searchVO.getRecordCountPerPage());
        paginationInfo.setPageSize(searchVO.getPageSize());

        searchVO.setFirstIndex(paginationInfo.getFirstRecordIndex());
        searchVO.setLastIndex(paginationInfo.getLastRecordIndex());
        searchVO.setRecordCountPerPage(paginationInfo.getRecordCountPerPage());

        int totCnt = boardService.selectBoardListCnt(searchVO);
        paginationInfo.setTotalRecordCount(totCnt);

        model.addAttribute("resultList", boardService.selectBoardList(searchVO));
        model.addAttribute("resultCnt", totCnt);
        model.addAttribute("paginationInfo", paginationInfo);

        return "board/boardList";
    }

    /**
     * 게시판 상세 조회
     */
    @RequestMapping(value = "view", method = RequestMethod.GET)
    public String selectBoard(
            @RequestParam("boardId") String boardId,
            Model model) throws Exception {
        model.addAttribute("result", boardService.selectBoard(boardId));
        return "board/boardView";
    }

    /**
     * 게시판 등록 화면
     */
    @RequestMapping(value = "insertForm", method = RequestMethod.GET)
    public String insertBoardForm(Model model) throws Exception {
        model.addAttribute("boardVO", new BoardVO());
        return "board/boardForm";
    }

    /**
     * 게시판 등록 처리
     */
    @RequestMapping(value = "insert", method = RequestMethod.POST)
    public String insertBoard(
            @ModelAttribute("boardVO") BoardVO boardVO,
            BindingResult bindingResult,
            Model model) throws Exception {

        if (bindingResult.hasErrors()) {
            return "board/boardForm";
        }

        boardService.insertBoard(boardVO);
        return "redirect:/board/list";
    }

    /**
     * 게시판 수정 화면
     */
    @RequestMapping(value = "updateForm", method = RequestMethod.GET)
    public String updateBoardForm(
            @RequestParam("boardId") String boardId,
            Model model) throws Exception {
        model.addAttribute("boardVO", boardService.selectBoard(boardId));
        return "board/boardForm";
    }

    /**
     * 게시판 수정 처리
     */
    @RequestMapping(value = "update", method = RequestMethod.POST)
    public String updateBoard(
            @ModelAttribute("boardVO") BoardVO boardVO) throws Exception {
        boardService.updateBoard(boardVO);
        return "redirect:/board/list";
    }

    /**
     * 게시판 삭제
     */
    @RequestMapping(value = "delete", method = RequestMethod.POST)
    public String deleteBoard(
            @RequestParam("boardId") String boardId) throws Exception {
        boardService.deleteBoard(boardId);
        return "redirect:/board/list";
    }
}
```

### Mapper XML 생성 예시

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE mapper PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN"
    "http://mybatis.org/dtd/mybatis-3-mapper.dtd">

<mapper namespace="boardDAO">

    <resultMap id="boardVO" type="egovframework.example.board.service.BoardVO">
        <result property="boardId" column="BOARD_ID"/>
        <result property="title" column="TITLE"/>
        <result property="content" column="CONTENT"/>
        <result property="regUserId" column="REG_USER_ID"/>
        <result property="regDate" column="REG_DATE"/>
    </resultMap>

    <!-- 목록 조회 -->
    <select id="selectBoardList" parameterType="boardVO" resultMap="boardVO">
        /* boardDAO.selectBoardList */
        SELECT BOARD_ID, TITLE, CONTENT, REG_USER_ID, REG_DATE
        FROM   TB_BOARD
        <where>
            <if test="searchKeyword != null and searchKeyword != ''">
                AND TITLE LIKE '%' || #{searchKeyword} || '%'
            </if>
        </where>
        ORDER BY REG_DATE DESC
        LIMIT #{firstIndex}, #{recordCountPerPage}
    </select>

    <!-- 목록 건수 -->
    <select id="selectBoardListCnt" parameterType="boardVO" resultType="int">
        /* boardDAO.selectBoardListCnt */
        SELECT COUNT(*)
        FROM   TB_BOARD
        <where>
            <if test="searchKeyword != null and searchKeyword != ''">
                AND TITLE LIKE '%' || #{searchKeyword} || '%'
            </if>
        </where>
    </select>

    <!-- 단건 조회 -->
    <select id="selectBoard" parameterType="String" resultMap="boardVO">
        /* boardDAO.selectBoard */
        SELECT BOARD_ID, TITLE, CONTENT, REG_USER_ID, REG_DATE
        FROM   TB_BOARD
        WHERE  BOARD_ID = #{boardId}
    </select>

    <!-- 등록 -->
    <insert id="insertBoard" parameterType="boardVO">
        /* boardDAO.insertBoard */
        <selectKey keyProperty="boardId" resultType="String" order="BEFORE">
            SELECT 'BOARD_' || LPAD(NEXTVAL('SEQ_BOARD'), 10, '0')
        </selectKey>
        INSERT INTO TB_BOARD (BOARD_ID, TITLE, CONTENT, REG_USER_ID, REG_DATE)
        VALUES (#{boardId}, #{title}, #{content}, #{regUserId}, NOW())
    </insert>

    <!-- 수정 -->
    <update id="updateBoard" parameterType="boardVO">
        /* boardDAO.updateBoard */
        UPDATE TB_BOARD
        SET    TITLE = #{title},
               CONTENT = #{content}
        WHERE  BOARD_ID = #{boardId}
    </update>

    <!-- 삭제 -->
    <delete id="deleteBoard" parameterType="String">
        /* boardDAO.deleteBoard */
        DELETE FROM TB_BOARD
        WHERE  BOARD_ID = #{boardId}
    </delete>

</mapper>
```

---

## 4. 모델 기반 Code Gen (ERD → 코드)

ERD 편집기에서 설계한 물리 모델로부터 코드를 생성:

### 실행 방법

1. ERD 파일 (.erd) 우클릭
2. **eGovFrame > Generate Code from Model** 선택
3. 생성 옵션 설정:
   - 패키지 구조
   - 생성할 파일 유형 선택 (VO, DAO, Service, Controller, Mapper XML)
4. **Generate** 클릭

### 생성 결과

ERD 테이블 → VO 자동 생성 예시:

```java
/**
 * 게시판 VO
 * @author Code Generator
 * @since 2026.03.01
 * Table: TB_BOARD
 */
@Getter
@Setter
@ToString
public class BoardVO extends ComDefaultVO implements Serializable {

    private static final long serialVersionUID = 1L;

    /** 게시판ID */
    private String boardId;

    /** 제목 */
    private String title;

    /** 내용 */
    private String content;

    /** 등록사용자ID */
    private String regUserId;

    /** 등록일시 */
    private String regDate;
}
```

---

## 5. 페이지네이션 VO (ComDefaultVO)

eGovFrame 코드 생성에서 검색/페이징에 사용되는 공통 VO:

```java
/**
 * eGovFrame 공통 VO - 검색/페이징 파라미터 포함
 */
public class ComDefaultVO implements Serializable {

    private static final long serialVersionUID = 1L;

    /** 검색 키워드 유형 */
    private String searchCondition = "";

    /** 검색 키워드 */
    private String searchKeyword = "";

    /** 현재 페이지 번호 */
    private int pageIndex = 1;

    /** 페이지당 레코드 수 */
    private int recordCountPerPage = 10;

    /** 페이지 사이즈 */
    private int pageSize = 10;

    /** 조회 시작 인덱스 */
    private int firstIndex = 1;

    /** 조회 마지막 인덱스 */
    private int lastIndex = 1;
}
```

---

## 6. 생성된 코드 커스터마이징

코드 생성은 **시작점**이지 최종 결과물이 아니다. 생성 후 필수 수정 사항:

| 수정 항목 | 설명 |
|---------|------|
| 비즈니스 로직 | Service Impl에 실제 비즈니스 로직 추가 |
| 검색 조건 | Mapper XML의 동적 SQL 조건 보완 |
| 유효성 검사 | Controller에 입력 유효성 검사 추가 |
| 예외 처리 | Service에 비즈니스 예외 처리 추가 |
| 권한 설정 | URL 권한, 메소드 권한 설정 |
| JSP 디자인 | 생성된 JSP에 실제 UI 디자인 적용 |

---

## 7. 사용자 정의 템플릿 작성

eGovFrame 코드 생성 도구는 **FreeMarker** 템플릿을 사용한다.

### 커스텀 Controller 템플릿 (예: CustomController.ftl)

```
@Controller
@RequestMapping("/${moduleName?uncap_first}/*")
public class ${moduleName}Controller {

    @Autowired
    private ${moduleName}Service ${moduleName?uncap_first}Service;

    @RequestMapping(value = "list", method = RequestMethod.GET)
    public String list(@ModelAttribute("searchVO") ${moduleName}VO searchVO,
                       Model model) throws Exception {
        model.addAttribute("resultList",
            ${moduleName?uncap_first}Service.select${moduleName}List(searchVO));
        return "${moduleName?uncap_first}/list";
    }
}
```

### 템플릿 등록

`eGovFrameCodeGen/templates/` 디렉토리에 템플릿 파일 배치 후 설정 파일에 등록

---

## 참고

- Code Generation 가이드: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.3
- eGovFrame 개발자 환경: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4.0:client
- FreeMarker 템플릿: https://freemarker.apache.org

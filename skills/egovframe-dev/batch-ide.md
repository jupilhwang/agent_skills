# Batch IDE 가이드 (eGovFrame 4.3)

## 개요

eGovFrame 기반의 배치 애플리케이션 개발을 위한 Batch IDE를 제공한다.  
Eclipse 기반의 Perspective, Menu, 배치 템플릿 생성 마법사, Batch Job/Job Launcher 마법사 등을 포함한다.  
Spring Batch 기반으로 대용량 데이터 처리에 최적화된 배치 프레임워크를 지원한다.

---

## 1. Batch IDE 구성 요소

| 구성 | 설명 |
|------|------|
| **Batch Perspective** | 배치 개발 전용 퍼스펙티브 |
| **Batch Menu** | 배치 개발 전용 메뉴 (eGovFrame Perspective 활성화 시) |
| **Batch Template Project Wizard** | 배치 템플릿 프로젝트 생성 마법사 |
| **Batch Job Wizard** | 배치 Job XML 파일 생성 마법사 |
| **Batch Job Launcher Wizard** | 배치 Job 실행 파일 생성 마법사 |
| **Batch Job Test Wizard** | 배치 Job 테스트 파일 생성 마법사 |

---

## 2. eGovFrame Batch Perspective 설정

### Perspective 변경 방법

1. Workbench 오른쪽 위 **Open Perspective** 버튼 클릭
2. **Other...** 선택
3. **eGovFrame** 선택 → **Open**

> 퍼스펙티브 변경 후 배치 메뉴가 보이지 않을 경우:  
> 퍼스펙티브 선택 아이콘 **우클릭 > Reset** 실행

---

## 3. eGovFrame Batch Menu

| 구분 | 메뉴 | 설명 |
|------|------|------|
| Start | New Boot Batch Template Project | eGovFrame Boot Batch Template Project 생성 마법사 실행 |
| Implementation | New Batch Job | 배치 작업 파일 생성 마법사 실행 |
| Implementation | New Batch Job Launcher | 배치 작업 실행 파일 생성 마법사 실행 |

---

## 4. Batch Template Project Wizard

### 마법사 실행

```
File > New > eGovFrame Boot Batch Template Project
또는
Ctrl+N → eGovFrame > eGovFrame Boot Batch Template Project → Next
```

### 생성 단계

1. **프로젝트 정보** 입력 (Project Name, Group Id, Artifact Id)
2. **Finish** 클릭

### 생성된 프로젝트 구조

```
{batch-project}/
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── egovframework/
│   │   │       └── batch/
│   │   │           ├── EgovBatchApplication.java      # Spring Boot 진입점
│   │   │           ├── job/                           # Job 설정
│   │   │           │   └── SampleJobConfig.java
│   │   │           ├── tasklet/                       # Tasklet
│   │   │           │   └── SampleTasklet.java
│   │   │           ├── reader/                        # ItemReader
│   │   │           │   └── SampleItemReader.java
│   │   │           ├── writer/                        # ItemWriter
│   │   │           │   └── SampleItemWriter.java
│   │   │           └── processor/                     # ItemProcessor
│   │   │               └── SampleItemProcessor.java
│   │   └── resources/
│   │       ├── application.properties
│   │       └── spring/
│   │           └── batch/
│   │               ├── job/                           # Job XML (레거시)
│   │               └── context-batch-*.xml
└── pom.xml
```

---

## 5. Batch Job Wizard (New Batch Job)

배치 Job XML 설정 파일을 생성하는 마법사다.

### 마법사 실행

```
eGovFrame 메뉴 > Implementation > New Batch Job
또는
Ctrl+N → eGovFrame > New Batch Job
```

### Job 구성 요소

| 항목 | 설명 | 세부 설정 |
|------|------|----------|
| **Job** | 전체 배치 프로세스 객체 | Job ID, Restartable, Job Listeners |
| **Step** | Job 내 독립적인 처리 단계 | Step Type, Step ID, next, Reader, Writer, Commit-Interval, Step Listeners |
| **Decision** | Step 흐름 제어 분기점 | Decision ID, Next(on, to), End(on, exit-code), Fail, Stop |

> **주의사항**:
> - 모든 Batch Job에는 Step이 1개 이상 반드시 등록되어야 한다.
> - 단일 Job에 Step 2개 이상 등록 시, `next` 속성을 반드시 지정해야 한다.
> - Batch Job 파일 생성 전, 입력 파일 디렉토리를 미리 준비하면 편리하다.
> - DB를 사용하는 배치 Job 설정 시, 관련 VO 클래스를 미리 작성한다.

### 생성된 Job XML 예시

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xmlns:batch="http://www.springframework.org/schema/batch"
    xsi:schemaLocation="
        http://www.springframework.org/schema/beans
        http://www.springframework.org/schema/beans/spring-beans-4.0.xsd
        http://www.springframework.org/schema/batch
        http://www.springframework.org/schema/batch/spring-batch.xsd">

    <batch:job id="sampleJob" restartable="false">
        <batch:step id="step1" next="step2">
            <batch:tasklet>
                <batch:chunk
                    reader="sampleItemReader"
                    processor="sampleItemProcessor"
                    writer="sampleItemWriter"
                    commit-interval="10"/>
            </batch:tasklet>
        </batch:step>
        <batch:step id="step2">
            <batch:tasklet ref="sampleTasklet"/>
        </batch:step>
    </batch:job>

</beans>
```

---

## 6. Batch Job Launcher Wizard (New Batch Job Launcher)

배치 Job 실행 파일(JobLauncher)을 생성하는 마법사다.

### 마법사 실행

```
eGovFrame 메뉴 > Implementation > New Batch Job Launcher
또는
Ctrl+N → eGovFrame > New Batch Job Launcher
```

### 생성된 Job Launcher 예시

```java
package egovframework.batch.launcher;

import org.springframework.batch.core.Job;
import org.springframework.batch.core.JobParameters;
import org.springframework.batch.core.JobParametersBuilder;
import org.springframework.batch.core.launch.JobLauncher;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

@Component
public class SampleJobLauncher {

    @Autowired
    private JobLauncher jobLauncher;

    @Autowired
    private Job sampleJob;

    public void launch() throws Exception {
        JobParameters params = new JobParametersBuilder()
            .addLong("timestamp", System.currentTimeMillis())
            .toJobParameters();

        jobLauncher.run(sampleJob, params);
    }
}
```

---

## 7. Spring Batch 핵심 컴포넌트 구현

### ItemReader (파일 읽기)

```java
package egovframework.batch.reader;

import org.springframework.batch.item.file.FlatFileItemReader;
import org.springframework.batch.item.file.mapping.BeanWrapperFieldSetMapper;
import org.springframework.batch.item.file.mapping.DefaultLineMapper;
import org.springframework.batch.item.file.transform.DelimitedLineTokenizer;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.core.io.ClassPathResource;
import egovframework.batch.vo.SampleVO;

@Configuration
public class BatchReaderConfig {

    @Bean
    public FlatFileItemReader<SampleVO> sampleItemReader() {
        FlatFileItemReader<SampleVO> reader = new FlatFileItemReader<>();
        reader.setResource(new ClassPathResource("data/input.csv"));
        reader.setLinesToSkip(1);  // 헤더 행 스킵

        DefaultLineMapper<SampleVO> lineMapper = new DefaultLineMapper<>();

        DelimitedLineTokenizer tokenizer = new DelimitedLineTokenizer();
        tokenizer.setNames("id", "name", "amount");

        BeanWrapperFieldSetMapper<SampleVO> fieldSetMapper = new BeanWrapperFieldSetMapper<>();
        fieldSetMapper.setTargetType(SampleVO.class);

        lineMapper.setLineTokenizer(tokenizer);
        lineMapper.setFieldSetMapper(fieldSetMapper);
        reader.setLineMapper(lineMapper);

        return reader;
    }
}
```

### ItemProcessor (데이터 변환)

```java
package egovframework.batch.processor;

import org.springframework.batch.item.ItemProcessor;
import egovframework.batch.vo.SampleVO;
import egovframework.batch.vo.OutputVO;

public class SampleItemProcessor implements ItemProcessor<SampleVO, OutputVO> {

    @Override
    public OutputVO process(SampleVO item) throws Exception {
        // null 반환 시 해당 아이템 스킵
        if (item.getAmount() < 0) {
            return null;
        }

        OutputVO output = new OutputVO();
        output.setId(item.getId());
        output.setName(item.getName().toUpperCase());
        output.setAmount(item.getAmount() * 1.1);  // 10% 가산
        return output;
    }
}
```

### ItemWriter (DB 저장)

```java
package egovframework.batch.writer;

import java.util.List;
import org.springframework.batch.item.ItemWriter;
import org.springframework.beans.factory.annotation.Autowired;
import egovframework.batch.mapper.OutputMapper;
import egovframework.batch.vo.OutputVO;

public class SampleItemWriter implements ItemWriter<OutputVO> {

    @Autowired
    private OutputMapper outputMapper;

    @Override
    public void write(List<? extends OutputVO> items) throws Exception {
        for (OutputVO item : items) {
            outputMapper.insertOutput(item);
        }
    }
}
```

---

## 8. Batch Job 실행 방법

### Spring Boot 진입점에서 실행

```java
@SpringBootApplication
@EnableBatchProcessing
public class EgovBatchApplication implements CommandLineRunner {

    @Autowired
    private JobLauncher jobLauncher;

    @Autowired
    private Job sampleJob;

    public static void main(String[] args) {
        SpringApplication.run(EgovBatchApplication.class, args);
    }

    @Override
    public void run(String... args) throws Exception {
        JobParameters params = new JobParametersBuilder()
            .addLong("run.id", System.currentTimeMillis())
            .toJobParameters();

        JobExecution execution = jobLauncher.run(sampleJob, params);
        System.out.println("Batch Status: " + execution.getStatus());
    }
}
```

### application.properties 배치 설정

```properties
# 배치 메타데이터 스키마 자동 생성
spring.batch.initialize-schema=always

# 애플리케이션 시작 시 자동 배치 실행 비활성화
spring.batch.job.enabled=false

# 특정 Job만 실행
spring.batch.job.names=sampleJob
```

---

## 9. Maven pom.xml 의존성

```xml
<!-- Spring Boot Batch Starter -->
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-batch</artifactId>
</dependency>

<!-- eGovFrame Batch -->
<dependency>
    <groupId>egovframework.rte</groupId>
    <artifactId>egovframework.rte.bat.core</artifactId>
    <version>${egovframework.version}</version>
</dependency>

<!-- H2 (개발 테스트용) -->
<dependency>
    <groupId>com.h2database</groupId>
    <artifactId>h2</artifactId>
    <scope>runtime</scope>
</dependency>

<!-- Test -->
<dependency>
    <groupId>org.springframework.batch</groupId>
    <artifactId>spring-batch-test</artifactId>
    <scope>test</scope>
</dependency>
```

---

## 10. Batch Job 단위 테스트

```java
package egovframework.batch.job;

import static org.junit.Assert.*;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.springframework.batch.core.BatchStatus;
import org.springframework.batch.core.JobExecution;
import org.springframework.batch.test.JobLauncherTestUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.junit4.SpringRunner;

@RunWith(SpringRunner.class)
@SpringBootTest
public class SampleJobTest {

    @Autowired
    private JobLauncherTestUtils jobLauncherTestUtils;

    @Test
    public void testSampleJob() throws Exception {
        // Job 실행
        JobExecution execution = jobLauncherTestUtils.launchJob();

        // 완료 상태 확인
        assertEquals(BatchStatus.COMPLETED, execution.getStatus());
    }

    @Test
    public void testStep1() throws Exception {
        // 특정 Step만 테스트
        JobExecution execution = jobLauncherTestUtils.launchStep("step1");
        assertEquals(BatchStatus.COMPLETED, execution.getStatus());
    }
}
```

---

## 참고

- Batch IDE 공식 가이드: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:dev4:imp:editor:batch_ide
- Batch Job Wizard PDF: http://maven.egovframe.go.kr/publist/HDD1/public/wiki_en/egovframe3.5/03.development_environment/6%20Batch%20Job%20Wizard.pdf
- Spring Batch 공식 문서: https://spring.io/projects/spring-batch
- eGovFrame Batch Core: https://www.egovframe.go.kr/wiki/doku.php?id=egovframework:rte2:brte:batch_core

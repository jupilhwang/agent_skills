# Kubernetes in Action 영한 용어집 매핑 가이드

> 쿠버네티스 공식 문서 한국어판의 표준 용어를 기준으로 『Kubernetes in Action』 번역 시 사용할 용어 매핑을 정리한다.
> 기준 버전: Kubernetes 1.36 (2026년 6월). 1.31~1.36에서 GA/안정화된 신규 용어를 반영했다.
> 원칙: 쿠버네티스 공식 문서 한국어판의 번역어를 최우선으로 따른다. 공식 번역어가 없는 경우 관행적 번역어를 사용하고 원어를 괄호로 병기한다.

---

## 1. 핵심 리소스 (Core Resources)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Pod | 파드 | 쿠버네티스 최소 배포 단위 |
| Node | 노드 | 클러스터 내 워커 머신 |
| Cluster | 클러스터 | 노드 집합 |
| Control Plane | 컨트롤 플레인 | 마스터 노드 구성 요소 총칭 |
| Namespace | 네임스페이스 | 리소스 격리 단위 |
| Container | 컨테이너 | |
| Image | 이미지 | 컨테이너 이미지 |
| Volume | 볼륨 | |
| PersistentVolume | 퍼시스턴트볼륨 | PV로 약칭 |
| PersistentVolumeClaim | 퍼시스턴트볼륨클레임 | PVC로 약칭 |
| StorageClass | 스토리지클래스 | |
| Pod Disruption Budget | 파드 디스럽션 버짓 | PDB로 약칭. 자발적 중단 시 최소 가용 보장 |
| Lease | 리스 | 리더 선출 등에 사용하는 임대 오브젝트 |
| LeaseCandidate | 리스후보 | 리더 선출 후보 |
| ClusterTrustBundle | 클러스터트러스트번들 | 클러스터 신뢰 번들 |
| Event | 이벤트 | 클러스터 내 상태 변화 기록 |
| LimitRange | 리밋 레인지 | 리소스 제한 범위 (섹션 9 참조) |
| ResourceQuota | 리소스 쿼터 | 네임스페이스 리소스 할당량 (섹션 9 참조) |
| PodTemplate | 파드템플릿 | 파드 템플릿 오브젝트 |
| ComponentStatus | 컴포넌트상태 | 컴포넌트 상태 조회 (레거시) |
| High Availability | 고가용성 | |
| Zone | 영역 | |
| Region | 리전 | |

## 2. 워크로드 (Workloads)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Deployment | 디플로이먼트 | |
| ReplicaSet | 레플리카셋 | |
| ReplicationController | 레플리케이션 컨트롤러 | 구식 리소스 |
| StatefulSet | 스테이트풀셋 | |
| DaemonSet | 데몬셋 | |
| Job | 잡 | |
| CronJob | 크론잡 | |
| Pod template | 파드 템플릿 | |
| Replica | 레플리카 | 복제본이라고도 함 |
| Rolling update | 롤링 업데이트 | |
| Rollback | 롤백 | |
| PodGroup | 파드그룹 | 코스케줄링을 위한 파드 그룹 |
| PodCertificateRequest | 파드인증서요청 | 파드 인증서 요청 |
| Completed Jobs Auto-cleanup | 완료된 잡 자동 정리 | 잡 완료 후 자동 삭제 (1.23~) |
| Pod failure policy | 파드 실패 정책 | 재시도 가능/불가능 실패 구분 |

## 3. 네트워킹 (Networking)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Service | 서비스 | |
| Ingress | 인그레스 | |
| Ingress controller | 인그레스 컨트롤러 | |
| Endpoint | 엔드포인트 | |
| EndpointSlice | 엔드포인트슬라이스 | |
| Network Policy | 네트워크 정책 | 네트워크 폴리시라고도 함 |
| Port forward | 포트 포워딩 | |
| Cluster IP | 클러스터 IP | |
| NodePort | 노드포트 | |
| LoadBalancer | 로드밸런서 | |
| Gateway API | 게이트웨이 API | |
| IPVS | IPVS | IP 가상 서버. kube-proxy 기본 모드 |
| WebSockets | 웹소켓 | SPDY를 대체하는 스트리밍 프로토콜 (1.31~) |
| ServiceCIDR | 서비스CIDR | 서비스 IP 주소 범위 |
| CIDR | CIDR | 클래스 없는 도메인 간 라우팅. 약어 그대로 |
| Dual-stack | 이중 스택 | IPv4/IPv6 동시 지원 |
| Headless Service | 헤드리스 서비스 | 클러스터 IP 없는 서비스 |
| ExternalName | 외부 이름 | 외부 서비스를 DNS 이름으로 참조 |
| IngressClass | 인그레스클래스 | 인그레스 컨트롤러 유형 정의 |
| IPAddress | IP주소 | IP 주소 오브젝트 |
| Topology-Aware Routing | 토폴로지 인지 라우팅 | 토폴로지 기반 트래픽 라우팅 |
| Network plugin | 네트워크 플러그인 | CNI 플러그인 |
| Traffic Policy | 트래픽 정책 | |

## 4. 구성과 보안 (Configuration & Security)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| ConfigMap | 컨피그맵 | |
| Secret | 시크릿 | |
| Label | 레이블 | |
| Annotation | 어노테이션 | |
| Selector | 셀렉터 | 레이블 셀렉터 |
| Field selector | 필드 셀렉터 | |
| ServiceAccount | 서비스어카운트 | |
| RBAC | RBAC | 역할 기반 접근 제어. 약어 그대로 사용 |
| Role | 롤 | |
| RoleBinding | 롤바인딩 | |
| ClusterRole | 클러스터롤 | |
| ClusterRoleBinding | 클러스터롤바인딩 | |
| Pod Security Standard | 파드 시큐리티 스탠다드 | |
| Pod Security Policy | 파드 시큐리티 폴리시 | ⚠️ 1.25에서 제거됨. Pod Security Admission으로 대체 |
| Pod Security Admission | 파드 시큐리티 어드미션 | |
| ValidatingAdmissionPolicy | 검증 어드미션 정책 | CEL 기반 검증. GA 1.30 |
| ValidatingAdmissionPolicyBinding | 검증 어드미션 정책 바인딩 | |
| MutatingAdmissionPolicy | 변경 어드미션 정책 | CEL 기반 변경. GA 1.36 |
| MutatingAdmissionPolicyBinding | 변경 어드미션 정책 바인딩 | |
| AppArmor | 앱아머 | 리눅스 보안 모듈. GA 1.31 |
| Bound ServiceAccount Token | 바인딩된 서비스어카운트 토큰 | 감사 추적 개선 |
| Structured Authentication Configuration | 구조화된 인증 구성 | |
| Structured Authorization Configuration | 구조화된 인가 구성 | |
| CertificateSigningRequest | 인증서서명요청 | CSR로 약칭 |
| Bootstrap Token | 부트스트랩 토큰 | 클러스터 조인용 인증 토큰 |
| Seccomp | 시콤프 | 리눅스 보안 프로필. 원어 그대로 |
| Cgroup v2 | cgroup v2 | 리눅스 컨트롤 그룹 v2 |
| ServiceAccountTokenVolumeProjection | 서비스어카운트토큰볼륨프로젝션 | 파드에 SA 토큰 마운트 |
| FlowSchema | 플로우스키마 | API 우선순위 및 공정성의 흐름 스키마 |
| PriorityLevelConfiguration | 우선순위수준구성 | API 요청 우선순위 수준 |

## 5. 스케줄링 (Scheduling)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Scheduler | 스케줄러 | |
| Taint | 테인트 | |
| Toleration | 톨러레이션 | |
| Node affinity | 노드 어피니티 | |
| Pod affinity | 파드 어피니티 | |
| Pod anti-affinity | 파드 안티 어피니티 | |
| Priority | 우선순위 | 파드 우선순위 |
| Preemption | 선점 | |
| Eviction | 축출 | |
| Cordon | 코든 | 스케줄링 비활성화 |
| Drain | 드레인 | 파드 이동 |
| Topology spread constraint | 토폴로지 분배 제약 조건 | |
| Pod scheduling readiness | 파드 스케줄링 준비성 | |
| Pod overhead | 파드 오버헤드 | 파드 리소스 오버헤드 |
| Workload-Aware Preemption | 워크로드 인식 선점 | |
| Scheduling Framework | 스케줄링 프레임워크 | 스케줄러 확장 아키텍처 |
| Node shutdown | 노드 셧다운 | 노드 우아한 종료 |
| Swap memory | 스왑 메모리 | 노드 스왑 지원 (1.22~) |
| PriorityClass | 우선순위클래스 | 파드 우선순위 정의 리소스 |
| RuntimeClass | 런타임클래스 | 컨테이너 런타임 선택 리소스 |

## 6. 스토리지 (Storage)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Volume | 볼륨 | |
| PersistentVolume | 퍼시스턴트볼륨 | |
| PersistentVolumeClaim | 퍼시스턴트볼륨클레임 | |
| StorageClass | 스토리지클래스 | |
| Dynamic provisioning | 동적 프로비저닝 | |
| Volume snapshot | 볼륨 스냅샷 | |
| Projected volume | 프로젝티드 볼륨 | |
| Ephemeral volume | 임시 볼륨 | |
| emptyDir | emptyDir | 그대로 사용 |
| hostPath | hostPath | 그대로 사용 |
| nfs | NFS | 약어 그대로 |
| CSI | CSI | 컨테이너 스토리지 인터페이스. 약어 그대로 |
| Access mode | 접근 모드 | |
| VolumeAttributesClass | 볼륨속성클래스 | |
| Image volume | 이미지 볼륨 | 컨테이너 이미지를 볼륨으로 마운트 |
| Recursive Read-Only Mount | 재귀 읽기 전용 마운트 | RRO. 볼륨 전체 읽기 전용 보장 |
| CSIDriver | CSI드라이버 | CSI 드라이버 오브젝트 |
| CSINode | CSI노드 | CSI 노드 정보 오브젝트 |
| VolumeAttachment | 볼륨어태치먼트 | 볼륨 연결 상태 오브젝트 |
| VolumeSnapshotClass | 볼륨스냅샷클래스 | 볼륨 스냅샷 클래스 |
| VolumeSnapshotContent | 볼륨스냅샷콘텐츠 | 볼륨 스냅샷 실체 |
| FlexVolume | 플렉스볼륨 | ⚠️ 레거시. CSI로 대체됨 |
| Volume health monitoring | 볼륨 상태 모니터링 | 볼륨 헬스 모니터링 |
| Reclaim Policy | 반환 정책 | |
| Storage Capacity | 스토리지 용량 | |

## 7. 컨트롤 플레인 구성 요소 (Control Plane Components)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| API server | API 서버 | |
| etcd | etcd | 그대로 사용 |
| Scheduler | 스케줄러 | |
| Controller manager | 컨트롤러 매니저 | |
| Cloud controller manager | 클라우드 컨트롤러 매니저 | |
| kubelet | kubelet | 그대로 사용 |
| kube-proxy | kube-proxy | 그대로 사용 |
| kubectl | kubectl | 그대로 사용 |
| kubeconfig | kubeconfig | 그대로 사용 |
| Aggregation Layer | 애그리게이션 레이어 | API 확장 계층 |

## 8. 프로브와 라이프사이클 (Probes & Lifecycle)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Liveness probe | 활성 프로브 | |
| Readiness probe | 준비성 프로브 | |
| Startup probe | 시작 프로브 | |
| Init container | 초기화 컨테이너 | |
| Sidecar container | 사이드카 컨테이너 | |
| Ephemeral container | 임시 컨테이너 | |
| Container lifecycle hook | 컨테이너 라이프사이클 훅 | |
| PostStart | PostStart | 그대로 사용 |
| PreStop | PreStop | 그대로 사용 |
| Pod lifecycle | 파드 라이프사이클 | |
| Pod condition | 파드 컨디션 | |
| Phase | 단계 | 파드 단계(Pending, Running, Succeeded, Failed, Unknown) |
| Restart policy | 재시작 정책 | |
| In-Place Pod Resize | 인플레이스 파드 리사이징 | 재시작 없이 리소스 변경. GA 1.35 |
| Disruption | 중단 | 자발적/비자발적 중단 |
| Graceful Node Shutdown | 우아한 노드 셧다운 | 노드 종료 시 파드 보호 |
| Pod QoS class | 파드 QoS 클래스 | Guaranteed/Burstable/BestEffort |
| Pod Security Context | 파드 시큐리티 컨텍스트 | 파드/컨테이너 보안 설정 |
| Health Check | 헬스 체크 | |

## 9. 관측성 (Observability)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Monitoring | 모니터링 | |
| Metrics | 메트릭 | |
| Logging | 로깅 | |
| Tracing | 추적 | |
| Auditing | 감사 | |
| Debugging | 디버깅 | |
| Troubleshooting | 트러블슈팅 | |
| System Logs | 시스템 로그 | |
| System Metrics | 시스템 메트릭 | |

## 10. 오토스케일링 (Autoscaling)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Horizontal Pod Autoscaler | Horizontal Pod Autoscaler | HPA로 약칭. 약어 그대로 사용. CEL 기반 메트릭 지원 |
| Vertical Pod Autoscaler | Vertical Pod Autoscaler | VPA로 약칭. 인플레이스 리사이징과 연동 |
| Cluster Autoscaler | Cluster Autoscaler | |
| Resource limit | 리소스 상한 | |
| Resource request | 리소스 요청 | |
| Resource quota | 리소스 쿼터 | |
| Limit range | 리밋 레인지 | |

## 11. API와 오브젝트 관리 (API & Object Management)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| API object | API 오브젝트 | |
| Custom Resource | 커스텀 리소스 | CR로 약칭 |
| CustomResourceDefinition | 커스텀리소스데피니션 | CRD로 약칭 |
| Operator pattern | 오퍼레이터 패턴 | |
| Admission controller | 어드미션 컨트롤러 | |
| Admission webhook | 어드미션 웹훅 | |
| Finalizer | 파이널라이저 | |
| Owner reference | 오너 레퍼런스 | |
| Garbage collection | 가비지 컬렉션 | 가비지 수집이라고도 함 |
| Deletion | 삭제 | |
| Update | 업데이트 | 갱신이라고도 함 |
| Patch | 패치 | |
| Apply | 적용 | kubectl apply |
| Create | 생성 | |
| Replace | 교체 | |
| Declarative | 선언형 | |
| Imperative | 명령형 | |
| CEL (Common Expression Language) | CEL (공통 표현식 언어) | 선언형 정책 표현. 약어 그대로 사용 |
| Group Version Resource | 그룹 버전 리소스 | GVR로 약칭 |
| Server-Side Apply | 서버 사이드 적용 | |
| Storage Version Migration | 스토리지 버전 마이그레이션 | |
| APIService | API서비스 | API 확장 등록 오브젝트 |
| ValidatingWebhookConfiguration | 검증웹훅구성 | 검증 웹훅 설정 |
| MutatingWebhookConfiguration | 변경웹훅구성 | 변경 웹훅 설정 |
| SubjectAccessReview | 서브젝트액세스리뷰 | 접근 권한 검토 |
| TokenReview | 토큰리뷰 | 토큰 인증 검토 |
| Storage version | 스토리지 버전 | API 버전 스토리지 |

## 12. 일반 용어 (General Terms)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Container runtime | 컨테이너 런타임 | |
| Container image | 컨테이너 이미지 | |
| Registry | 레지스트리 | |
| Repository | 리포지터리 | |
| Tag | 태그 | |
| Manifest | 매니페스트 | |
| YAML | YAML | 그대로 사용 |
| Desired state | 의도한 상태 | 원하는 상태라고도 함 |
| Current state | 현재 상태 | |
| Reconciliation | 조정 | 리컨실리에이션이라고도 함 |
| Self-healing | 자가 치유 | |
| Blue-green deployment | 블루-그린 배포 | |
| Canary deployment | 카나리 배포 | |
| Rolling update | 롤링 업데이트 | |
| Downward API | 다운워드 API | |
| Environment variable | 환경 변수 | |
| Resource | 리소스 | |
| Workload | 워크로드 | |
| Proxy | 프락시 | 프록시가 아님 |
| Addon | 애드온 | |
| Feature gate | 피처 게이트 | 기능 게이트라고도 함 |
| Cgroup | cgroup | 그대로 사용 |
| Namespace | 네임스페이스 | |
| Container Device Interface | 컨테이너 디바이스 인터페이스 | CDI로 약칭 |
| Device | 디바이스 | DRA에서 관리하는 인프라 리소스 |
| Duration | 기간 | Go time.Duration 형식 |
| Mixed Version Proxy | 믹스드 버전 프락시 | MVP로 약칭 |
| Version Skew Policy | 버전 스큐 정책 | 컴포넌트 간 버전 차이 허용 범위 |
| Protocol Modernization | 프로토콜 현대화 | SPDY→WebSockets 전환 |
| API Group | API 그룹 | 관련 API 경로 집합 |
| API-initiated eviction | API를 이용한 축출 | Eviction API를 통한 파드 종료 |
| cAdvisor | cAdvisor | 컨테이너 어드바이저. 원어 그대로 |
| Condition | 컨디션 | 리소스 상태 필드 |
| Container Runtime Interface | 컨테이너 런타임 인터페이스 | CRI로 약칭 |
| containerd | containerd | 컨테이너 런타임. 원어 그대로 |
| CRI-O | CRI-O | OCI 호환 컨테이너 런타임. 원어 그대로 |
| Device Plugin | 디바이스 플러그인 | 하드웨어 가속기 연동 인터페이스 |
| Kubeadm | kubeadm | 클러스터 설치 도구. 원어 그대로 |
| Minikube | Minikube | 로컬 K8s 실행 도구. 원어 그대로 |
| Master | 마스터 | ⚠️ 레거시 용어. 컨트롤 플레인으로 대체 |
| Immutable Infrastructure | 불변 인프라 | 변경 불가능한 인프라 |
| Scheduling Framework | 스케줄링 프레임워크 | 스케줄러 확장 아키텍처 (섹션 5 참조) |
| User namespace | 사용자 네임스페이스 | 컨테이너 권한 격리 |
| Kustomize | Kustomize | 매니페스트 커스터마이징 도구. 원어 그대로 |
| Helm | Helm | 패키지 매니저. 원어 그대로 |
| JWT (JSON Web Token) | JWT (JSON 웹 토큰) | 인증 토큰. 약어 그대로 사용 |
| Dockershim | 도커심 | ⚠️ 1.24에서 제거됨 |
| crictl | crictl | 컨테이너 런타임 CLI. 원어 그대로 |
| CoreDNS | CoreDNS | 클러스터 DNS. 원어 그대로 |
| Dependent | 종속 | 리소스 종속 관계 |

## 13. 번역 시 주의사항

### 13.1 원어 병기 원칙
- 쿠버네티스 리소스 유형(Pod, Service, Deployment 등)은 **최초 등장 시에만** 한국어와 함께 원어를 괄호로 병기한다.
  - 예: "파드(Pod)는 쿠버네티스에서 가장 작은 배포 단위다."
  - 이후에는 한국어 번역어만 사용한다.
- 약어(CSI, RBAC, HPA 등)는 원어 그대로 사용한다.
- kubectl, kubelet, kube-proxy 등 CLI 도구명은 원어 그대로 사용한다.

### 13.2 복합어 번역 원칙
- 영어 복합어(PersistentVolumeClaim)는 한국어에서도 붙여 쓴다.
  - 예: 퍼시스턴트볼륨클레임 (O), 퍼시스턴트 볼륨 클레임 (X)
- 단, 약어(PV, PVC, CRD)는 독립적으로 사용할 때 띄어 쓴다.
  - 예: "PV를 생성한다."

### 13.3 동사 번역
- create → 생성하다 (만들다 X)
- delete → 삭제하다 (지우다 X)
- update → 업데이트하다 (갱신하다도 가능)
- deploy → 배포하다
- scale → 스케일하다 (확장하다/축소하다도 가능하나 문맥에 따라 선택)
- expose → 노출하다 (서비스로 노출하다)
- bind → 바인딩하다 (묶다 X)
- mount → 마운트하다
- provision → 프로비저닝하다 (제공하다 X)
- schedule → 스케줄링하다 (할당하다도 가능하나 문맥에 따라 선택)
- evict → 축출하다 (제거하다 X)
- drain → 드레인하다 (비우다 X)
- cordon → 코든하다 (막다 X)
- roll out → 롤아웃하다
- roll back → 롤백하다
- resize → 리사이징하다 (크기를 조정하다도 가능하나 기술 용어 우선)
- disrupt → 중단하다 (방해하다 X)
- shutdown → 셧다운하다 (종료하다도 가능하나 기술 용어 우선)

### 13.4 혼용 주의 용어

| 영어 | 번역어 A (권장) | 번역어 B (비권장) | 비고 |
|------|------------------|-------------------|------|
| desired state | 의도한 상태 | 원하는 상태 | 공식 문서 기준 |
| reconciliation | 조정 | 리컨실리에이션 | 한국어 우선 |
| garbage collection | 가비지 컬렉션 | 가비지 수집 | 기술 용어는 음독 |
| proxy | 프락시 | 프록시 | 외래어 표기법 기준 |
| node | 노드 | 노드(node) | 최초 등장 시만 원어 병기 |
| container | 컨테이너 | 콘테이너 | 외래어 표기법 기준 |
| etcd | etcd | 이티시디 | 원어 그대로 |
| manifest | 매니페스트 | 메니페스트 | 외래어 표기법 기준 |
| disruption | 중단 | 디스럽션 | 공식 문서 기준 |
| device | 디바이스 | 장치 | 기술 용어는 음독 |
| duration | 기간 | 듀레이션 | Go 형식 컨텍스트 |
| eviction | 축출 | 이비션 | 공식 문서 기준 |
| condition | 컨디션 | 상태 | 기술 용어는 음독 |
| master | 컨트롤 플레인 | 마스터 | 레거시 용어 대체 |
| graceful shutdown | 우아한 종료 | 정상 종료 | 공식 문서 기준 |
| runtime class | 런타임클래스 | 런타임 클래스 | 복합어는 붙여 쓰기 |
| priority class | 우선순위클래스 | 우선순위 클래스 | 복합어는 붙여 쓰기 |

## 14. 동적 리소스 할당 (Dynamic Resource Allocation)

| 영어 원어 | 한국어 번역어 | 비고 |
|-----------|---------------|------|
| Dynamic Resource Allocation | 동적 리소스 할당 | DRA로 약칭. GA 1.36 |
| ResourceClaim | 리소스클레임 | 파드가 하드웨어를 요청하는 티켓 |
| ResourceClaimTemplate | 리소스클레임템플릿 | 워크로드용 동적 클레임 생성 템플릿 |
| DeviceClass | 디바이스클래스 | DRA에서 디바이스 범주 정의 |
| ResourceSlice | 리소스슬라이스 | 노드의 가용 하드웨어 용량 표현 |
| DeviceTaintRule | 디바이스테인트규칙 | 디바이스 테인트 규칙 |
| ResourcePoolStatusRequest | 리소스풀상태요청 | 리소스 풀 상태 요청 |

---

## Quick Reference — Top 20

| 영어 | 한국어 |
|------|--------|
| Pod | 파드 |
| Container | 컨테이너 |
| Node | 노드 |
| Cluster | 클러스터 |
| Service | 서비스 |
| Deployment | 디플로이먼트 |
| ReplicaSet | 레플리카셋 |
| StatefulSet | 스테이트풀셋 |
| DaemonSet | 데몬셋 |
| ConfigMap | 컨피그맵 |
| Secret | 시크릿 |
| Namespace | 네임스페이스 |
| Label | 레이블 |
| Annotation | 어노테이션 |
| Volume | 볼륨 |
| PersistentVolume | 퍼시스턴트볼륨 |
| Ingress | 인그레스 |
| Scheduler | 스케줄러 |
| Controller | 컨트롤러 |
| Autoscaling | 오토스케일링 |

---

## 업데이트 로그

| 일자 | 변경 내용 | 작업자 |
|------|----------|--------|
| 2026-07-24 | terminology.md 병합. 관측성 섹션 추가. Quick Reference 추가. | |
| 2026-06-18 | PriorityClass, RuntimeClass 등 최종 누락 용어 보완 | jupil.hwang@gmail.com |
| 2026-06-18 | Kubernetes 1.0~1.36 전면 누락 용어 보완. 공식 용어집 기준 50+ 용어 추가. | jupil.hwang@gmail.com |
| 2026-06-18 | Kubernetes 1.36 기준 용어 업데이트. DRA, 인플레이스 리사이징, CEL/어드미션 정책, AppArmor 등 신규 용어 추가. Pod Security Policy 폐지 표시. | jupil.hwang@gmail.com |
| 2026-06-18 | 용어집 최초 생성 | |

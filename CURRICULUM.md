# 커리큘럼 (56일)

하루 한 단원. 7일째는 그 주의 실습을 묶어 결과물을 만들고 회고한다.
교안은 이 표의 순서대로 `lessons/dayNN.html`에 하루 하나씩 추가된다.

| Day | 주 | 주제 | 목표 |
|---|---|---|---|
| 1 | 1 | 메모리 계층과 지연시간 | 포인터 추적 벤치마크로 L1·L2·DRAM 지연 차이를 직접 재고, CXL 메모리가 계층의 어디에 들어가는지 이해 |
| 2 | 1 | NUMA 기초 | 노드·거리 표·로컬/원격 접근 비용을 이해하고 numactl·libnuma가 하는 일을 정리 |
| 3 | 1 | PCIe 기초: 링크·BAR·MMIO·DMA | 장치가 설정 공간·BAR·DMA로 호스트와 대화하는 방식을 소켓 통신과 비교해 이해 |
| 4 | 1 | CXL 개요: CXL.io·CXL.cache·CXL.mem | 세 프로토콜과 Type 1/2/3 장치의 차이, CXL 1.1·2.0·3.x에서 달라진 점 |
| 5 | 1 | CXL 메모리 장치와 HDM 디코더 | 호스트 물리 주소가 루트 포트·디코더를 거쳐 장치 메모리로 가는 경로와 인터리브 |
| 6 | 1 | CXL 메모리가 OS에 보이는 두 방식 | system-ram(NUMA 노드)과 devdax(장치 파일)의 차이, 메모리 계층화(tiering)의 목적 |
| 7 | 1 | 주간 실습: 메모리 지연 측정기 | Day 1 벤치마크를 크기·스트라이드·스레드 수 옵션으로 확장하고 결과 표와 회고 작성 |
| 8 | 2 | Linux 실습 VM 준비 | Mac에서 QEMU(aarch64, HVF 가속)로 Linux VM을 만들고 SSH·공유 폴더·디스크 용량 관리 |
| 9 | 2 | QEMU의 CXL 장치 옵션 | 공식 문서로 cxl 호스트 브리지·루트 포트·type3 장치·고정 메모리 창 옵션의 뜻을 정리 |
| 10 | 2 | CXL 장치가 달린 VM 부팅 | x86_64 q35 에뮬레이션으로 CXL type3 장치를 붙여 부팅하고 dmesg·lspci로 확인 |
| 11 | 2 | cxl-cli로 토폴로지 보기 | cxl list로 포트·디코더·메모리 장치를 열거하고 sysfs 구조와 연결 |
| 12 | 2 | region 만들기 | cxl create-region으로 영역을 만들고 인터리브 설정이 주소 배치에 주는 영향 확인 |
| 13 | 2 | daxctl과 numactl | devdax와 system-ram을 오가며 바꾸고 numactl로 CXL 노드에 메모리를 할당 |
| 14 | 2 | 주간 실습: CXL 노드에 프로그램 올리기 | VM 구성 재현 스크립트를 정리하고 로컬 노드와 CXL 노드의 지연을 비교, 회고 |
| 15 | 3 | 커널 모듈 빌드 환경 | 배포판 커널 헤더와 Kbuild로 트리 밖(out-of-tree) 모듈을 빌드 |
| 16 | 3 | 모듈 수명주기 | init·exit, printk, modinfo, insmod·rmmod·dmesg로 모듈 한 개를 올리고 내림 |
| 17 | 3 | 모듈 파라미터와 sysfs | module_param과 sysfs 속성으로 값을 노출하고 바꾸기 |
| 18 | 3 | 커널 메모리 할당 | kmalloc·vmalloc·alloc_pages와 GFP 플래그를 사용자 공간 malloc과 비교 |
| 19 | 3 | 커널 동기화 | spinlock·mutex·atomic·RCU 개념을 pthread 동기화와 비교 |
| 20 | 3 | 커널 디버깅 | dynamic debug, ftrace function tracer, oops 메시지 읽기 |
| 21 | 3 | 주간 실습: 통계 sysfs 모듈 | 카운터를 sysfs로 노출하는 모듈을 완성하고 동시 접근을 시험, 회고 |
| 22 | 4 | 문자 장치와 file_operations | cdev 등록과 open·read·write 구현 |
| 23 | 4 | ioctl 인터페이스 설계 | 명령 번호 규칙, copy_from_user, 32/64비트 ABI 호환 |
| 24 | 4 | mmap 구현 | remap_pfn_range로 커널 버퍼를 사용자 공간에 매핑하고 zero-copy 효과 확인 |
| 25 | 4 | DMA 개념과 API | coherent·streaming DMA, IOMMU, dma_alloc_coherent |
| 26 | 4 | PCI 드라이버 골격 | pci_driver의 probe·remove, BAR 매핑, QEMU edu 장치 인식 |
| 27 | 4 | 인터럽트와 MSI | request_irq, threaded irq, 하반부 처리 |
| 28 | 4 | 주간 실습: QEMU edu 장치 드라이버 | edu PCI 장치용 문자 장치 드라이버(ioctl·mmap·인터럽트) 완성, 회고 |
| 29 | 5 | DKMS 패키징 | 모듈을 DKMS로 등록해 커널이 바뀌어도 다시 빌드되게 만들기 |
| 30 | 5 | Linux CXL 서브시스템 구조 | drivers/cxl의 core·pci·acpi·mem 계층과 객체 관계 읽기 |
| 31 | 5 | CXL 메일박스와 명령 | 메모리 장치 메일박스, IDENTIFY 등 명령 흐름과 cxl-cli 대응 관계 |
| 32 | 5 | DAX 서브시스템 | device-dax, /dev/daxX.Y, 정렬 제약과 sysfs 속성 |
| 33 | 5 | devdax mmap 실습 | 사용자 공간에서 /dev/dax를 mmap해 읽고 쓰며 정렬 단위 확인 |
| 34 | 5 | 메모리 핫플러그와 계층화 | memory hotplug, 페이지 demotion·promotion 개념과 커널 설정 |
| 35 | 5 | 주간 실습: CXL 영역을 devdax로 쓰는 프로그램 | 영역 생성부터 mmap 접근까지 한 번에 돌리는 도구 작성, 회고 |
| 36 | 6 | 할당기 설계 기초 | bump·free list·단편화, malloc 구현이 신경 쓰는 것 |
| 37 | 6 | 크기 클래스와 slab식 할당 | size class와 메타데이터 배치로 작은 할당을 빠르게 |
| 38 | 6 | buddy 할당 | 2의 거듭제곱 분할·병합으로 큰 블록 관리 |
| 39 | 6 | 스레드 안전 할당기 | 락과 스레드별 캐시, false sharing 피하기 |
| 40 | 6 | NUMA 인지 할당 | mbind·set_mempolicy와 노드별 풀 |
| 41 | 6 | devdax 백엔드 할당기 | /dev/dax 영역을 풀로 쓰는 C++ 할당기 구현 |
| 42 | 6 | 주간 실습: 할당기 벤치마크 | malloc 대비 처리량·지연·단편화를 재고 결과 표 작성, 회고 |
| 43 | 7 | C ABI와 라이브러리 설계 | 불투명 핸들, 오류 코드, 버전 관리로 오래 가는 C API 만들기 |
| 44 | 7 | CMake 빌드와 테스트 | CMake 프로젝트 구성, GoogleTest·ctest 연동 |
| 45 | 7 | pybind11 바인딩 | C++ 할당기를 Python 모듈로 노출 |
| 46 | 7 | 버퍼 프로토콜과 zero-copy | 할당한 메모리를 numpy 배열로 복사 없이 넘기기 |
| 47 | 7 | 패키징 | scikit-build-core로 wheel 만들기 |
| 48 | 7 | 장치 런타임의 구조 | 장치 열거·메모리·큐·동기화 계층을 GPU 런타임 개념과 비교 |
| 49 | 7 | 주간 실습: 미니 SDK | C 라이브러리와 Python 패키지를 묶은 미니 SDK 완성, 회고 |
| 50 | 8 | perf 기초 | perf stat·record·report와 하드웨어 카운터 |
| 51 | 8 | ftrace와 trace-cmd | 커널 함수 경로와 지연을 추적 |
| 52 | 8 | valgrind와 sanitizer | memcheck, ASan·TSan으로 메모리·경쟁 버그 찾기 |
| 53 | 8 | 메모리 대역폭·지연 벤치마크 | STREAM 방식 대역폭 측정과 지연 측정을 비교해 해석 |
| 54 | 8 | 성능 회귀 CI | GitHub Actions에서 벤치마크를 돌리고 회귀를 잡는 구조 |
| 55 | 8 | 포트폴리오 정리 | README, 설계 문서, 결과 표로 저장소를 정리 |
| 56 | 8 | 주간 실습·회고: 56일 정리 | 만든 것과 잰 것을 경력 항목으로 정리하고 다음 학습 계획 세우기 |

# CXL 시스템 소프트웨어 학습 (8주, 56일)

교안 보기: https://h9379203.github.io/cxl-systems-study/

CXL(Compute Express Link) 메모리 장치를 서버에서 쓰게 해 주는 호스트 쪽 시스템 소프트웨어(런타임, SDK, 드라이버 인터페이스)를 하루 한 단원씩 익힌다.

- 대상: C/C++·Linux·멀티스레드·통신 경력이 길고, 커널 드라이버와 CXL은 처음인 개발자
- 하루 분량: 60~90분 (예측 → 그림 → 실습 → 확인 문제)
- 환경: MacBook Pro M4(메모리 24GB). Day 1~7은 macOS에서, Day 8부터는 QEMU로 띄운 Linux VM에서 실습한다. CXL 장치는 QEMU의 에뮬레이션으로 다룬다.
- 디스크 여유가 작다. VM 이미지와 빌드 산출물은 `vm/`, `build/`에 두며 Git에 올리지 않는다.

## 다루는 기술

| 기술 | 주차 |
|---|---|
| 메모리 계층, NUMA, PCIe, CXL 프로토콜과 장치 유형 | 1 |
| QEMU CXL 에뮬레이션, cxl-cli, region, daxctl, numactl | 2 |
| Linux 커널 모듈(빌드, sysfs, 메모리 할당, 동기화, 디버깅) | 3 |
| 장치 드라이버(문자 장치, ioctl, mmap, DMA, PCI, 인터럽트) | 4 |
| DKMS, Linux CXL 서브시스템, DAX, 메모리 계층화 | 5 |
| 메모리 할당기(size class, buddy, 스레드 캐시, NUMA, devdax 백엔드) | 6 |
| C ABI, CMake, pybind11, zero-copy, 패키징, 장치 런타임 구조 | 7 |
| perf, ftrace, sanitizer, 대역폭·지연 벤치마크, 성능 회귀 CI | 8 |

전체 일정은 [CURRICULUM.md](CURRICULUM.md)에 있다.

## 진행 방식

- 매일 아침 그날의 교안이 `lessons/dayNN.html`로 추가된다.
- 교안은 대화형 HTML이다. 먼저 예측하고, 그림을 조작해 맞춰 본 뒤, 실습 코드를 복사해 돌린다. GitHub 저장소 화면에서는 소스만 보이므로 위의 Pages 주소로 연다.
- 실습 코드는 `labs/dayNN/`에 둔다. 측정 결과도 함께 커밋해 두고 주간 실습에서 다시 쓴다.

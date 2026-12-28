// 포인터 추적으로 메모리 계층별 지연시간을 잰다.
// 사용: ./chase [최대 MB]   (기본 512)
#define _POSIX_C_SOURCE 199309L
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define LINE 64                      /* 캐시 라인 크기(바이트) */
typedef struct node { struct node *next; char pad[LINE - sizeof(void *)]; } node;

/* 배열 주소를 전역에 흘려 두면, 컴파일러가 측정 루프를 시계 호출 밖으로 옮기지 못한다. */
node *volatile g_escape;

static double now_ns(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec * 1e9 + t.tv_nsec;
}

/* n개 노드를 무작위 순서의 원형 리스트로 잇는다. 하드웨어 프리페처가 다음 주소를 맞히지 못하게 한다. */
static node *build(size_t n) {
    node *a = aligned_alloc(LINE, n * sizeof(node));
    size_t *idx = malloc(n * sizeof(size_t));
    if (!a || !idx) { perror("alloc"); exit(1); }
    for (size_t i = 0; i < n; i++) idx[i] = i;
    for (size_t i = n - 1; i > 0; i--) {             /* Fisher-Yates 섞기 */
        size_t j = (size_t)rand() % (i + 1);
        size_t t = idx[i]; idx[i] = idx[j]; idx[j] = t;
    }
    for (size_t i = 0; i < n; i++) a[idx[i]].next = &a[idx[(i + 1) % n]];
    free(idx);
    return a;
}

int main(int argc, char **argv) {
    size_t max_mb = argc > 1 ? strtoul(argv[1], NULL, 10) : 512;
    srand(1);
    printf("%10s %10s\n", "크기", "ns/load");
    for (size_t kb = 4; kb <= max_mb * 1024; kb *= 2) {
        size_t n = kb * 1024 / sizeof(node);
        node *a = build(n);
        node *p = a;
        g_escape = a;
        size_t steps = 20u * 1000 * 1000;
        for (size_t i = 0; i < n; i++) p = p->next;  /* 한 바퀴 돌려 캐시·TLB를 데운다 */
        double t0 = now_ns();
        for (size_t i = 0; i < steps; i++) p = p->next;
        double t1 = now_ns();
        g_escape = p;                                /* 루프 결과를 써서 지우지 못하게 */
        if (kb < 1024) printf("%8zuKB %10.2f\n", kb, (t1 - t0) / steps);
        else           printf("%8zuMB %10.2f\n", kb / 1024, (t1 - t0) / steps);
        free(a);
    }
    return 0;
}

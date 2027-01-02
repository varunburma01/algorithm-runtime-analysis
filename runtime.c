/* Portable coursework-inspired benchmark; no original timings claimed. See README.md for provenance. */
#include <stdio.h>
#include <time.h>
#include <stdint.h>
int main(void) {
    volatile uint64_t sink = 0;
    puts("n,operations,cpu_seconds");
    for(int n=100;n<=500;n+=100) {
        clock_t start=clock();
        for(int repeat=0;repeat<100;repeat++) {
            for(int i=0;i<n;i++) for(int j=0;j<n;j++) sink+=(uint64_t)(i+j);
        }
        double elapsed=(double)(clock()-start)/CLOCKS_PER_SEC;
        printf("%d,%llu,%.6f\n",n,(unsigned long long)100*n*n,elapsed);
    }
    return sink==0;
}

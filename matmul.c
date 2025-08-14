#include <stdio.h>
#include <stdlib.h>
int main()
{ 
int N = rand() % 100 + 100; 
int A[N][N], B[N][N], C[N][N];

for (int i = 0; i < N; i++) {
    for (int j = 0; j < N; j++) {
        A[i][j] =rand() % 10;
        B[i][j] =rand() % 10;
        C[i][j] = 0;
    }
}
for (int i = 0; i < N; i++) {
    for (int j = 0; j < N; j++) {
        for (int k = 0; k < N; k++) {
            C[i][j] += A[i][k] * B[k][j];
        }
    }
}
printf("done\n");

return 0;
}
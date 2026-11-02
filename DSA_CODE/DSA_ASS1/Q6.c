#include <stdio.h>

int getRankInStream(int stream[], int size, int x) {
    int rank = 0;
    for (int i = 0; i < size; i++) {
        if (stream[i] <= x) {
            rank++;
        }
    }
    return rank;
}

int main() {
    int stream[] = {10, 20, 15, 3, 4, 4, 1};
    int size = sizeof(stream) / sizeof(stream[0]);
    int x = 4;
    
    int rank = getRankInStream(stream, size, x);
    printf("4. Rank of Element in Stream:\n");
    printf("Rank of %d is: %d\n", x, rank);
    
    return 0;
}


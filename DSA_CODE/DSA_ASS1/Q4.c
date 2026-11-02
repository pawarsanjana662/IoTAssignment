#include <stdio.h>

int findNthOccurrence(int arr[], int size, int target, int n) {
    int count = 0;
    
    for (int i = 0; i < size; i++) {
        if (arr[i] == target) {
            count++;
            if (count == n) {
                return i; // Found the nth occurrence
            }
        }
    }
    return -1; // nth occurrence does not exist
}

int main() {
    int arr[] = {5, 8, 5, 3, 5, 7, 9};
    int size = sizeof(arr) / sizeof(arr[0]);
    int target = 5, n = 3;
    
    int index = findNthOccurrence(arr, size, target, n);
    printf("2. Nth Occurrence Linear Search:\n");
    printf("The %d-th occurrence of %d is at index: %d\n\n", n, target, index);
    
    return 0;
}


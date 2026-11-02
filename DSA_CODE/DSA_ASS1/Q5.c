#include <stdio.h>

int firstNonRepeating(int arr[], int size) {
    for (int i = 0; i < size; i++) {
        int count = 0;
        for (int j = 0; j < size; j++) {
            if (arr[i] == arr[j]) {
                count++;
            }
        }
        // If the frequency of the element is 1, it's non-repeating
        if (count == 1) {
            return arr[i];
        }
    }
    return -1; // If all elements repeat
}

int main() {
    int arr[] = {1, 2, 3, -1, 2, 1, 0, 4, -1, 7, 8};
    int size = sizeof(arr) / sizeof(arr[0]);
    
    int result = firstNonRepeating(arr, size);
    printf("3. First Non-Repeating Element:\n");
    printf("Output: %d\n\n", result);
    
    return 0;
}


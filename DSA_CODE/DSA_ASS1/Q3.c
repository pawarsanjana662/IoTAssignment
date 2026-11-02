#include <stdio.h>

int binarySearchDescending(int arr[], int size, int target) {
    int low = 0;
    int high = size - 1;

    while (low <= high) {
        int mid = low + (high - low) / 2;

        if (arr[mid] == target) {
            return mid; // Target found
        }
        // If target is smaller, look to the right side
        else if (target < arr[mid]) {
            low = mid + 1;
        }
        // If target is larger, look to the left side
        else {
            high = mid - 1;
        }
    }
    return -1; // Target not found
}

int main() {
    int arr[] = {90, 75, 60, 45, 30, 15};
    int size = sizeof(arr) / sizeof(arr[0]);
    int target = 45;
    
    int index = binarySearchDescending(arr, size, target);
    printf("1. Descending Binary Search:\n");
    if (index != -1) printf("Element %d found at index %d\n\n", target, index);
    else printf("Element %d not found\n\n", target);
    
    return 0;
}


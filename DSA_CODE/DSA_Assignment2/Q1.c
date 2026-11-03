#include <stdio.h>
#define SIZE 5

void insertion_sort_descending(int arr[], int n)
{
    int i, j, key;

    for (i = 1; i < n; i++)
    {
        key = arr[i];
        j = i - 1;

        /* Move smaller elements one position to the right. */
        while (j >= 0 && arr[j] < key)
        {
            arr[j + 1] = arr[j];
            j--;
        }

        arr[j + 1] = key;
    }
}

int main(void)
{
    int arr[SIZE] = {45, 12, 78, 23, 34};
    int i;

    insertion_sort_descending(arr, SIZE);

    printf("Array in descending order: ");
    for (i = 0; i < SIZE; i++)
        printf("%d ", arr[i]);

    printf("\\n");
    return 0;
}

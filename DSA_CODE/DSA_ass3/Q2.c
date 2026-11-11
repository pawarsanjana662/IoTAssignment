#include <stdio.h>
#define SIZE 5

int main()
{
    int arr[SIZE];
    int stack[SIZE];
    int top = -1;
    int i;

    printf("Enter %d array elements:\n", SIZE);

    for (i = 0; i < SIZE; i++)
    {
        scanf("%d", &arr[i]);
    }

    // Push array elements into stack
    for (i = 0; i < SIZE; i++)
    {
        top++;
        stack[top] = arr[i];
    }

    // Pop elements and store back into array
    for (i = 0; i < SIZE; i++)
    {
        arr[i] = stack[top];
        top--;
    }

    printf("Reversed array:\n");

    for (i = 0; i < SIZE; i++)
    {
        printf("%d ", arr[i]);
    }

    printf("\n");

    return 0;
}

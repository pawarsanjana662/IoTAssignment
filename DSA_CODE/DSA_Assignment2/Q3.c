#include <stdio.h>
#define SIZE 5

int queue[SIZE];
int front = 0;
int rear = 0;       /* Next free position. */
int count = 0;      /* Number of elements currently in queue. */

int is_empty(void)
{
    return count == 0;
}

int is_full(void)
{
    return count == SIZE;
}

void enqueue(int value)
{
    if (is_full())
    {
        printf("Queue is full.\\n");
        return;
    }

    queue[rear] = value;
    rear = (rear + 1) % SIZE;
    count++;
    printf("%d inserted.\\n", value);
}

void dequeue(void)
{
    if (is_empty())
    {
        printf("Queue is empty.\\n");
        return;
    }

    printf("Deleted element: %d\\n", queue[front]);
    front = (front + 1) % SIZE;
    count--;
}

void display(void)
{
    int i, index;

    if (is_empty())
    {
        printf("Queue is empty.\\n");
        return;
    }

    printf("Queue: ");
    for (i = 0; i < count; i++)
    {
        index = (front + i) % SIZE;
        printf("%d ", queue[index]);
    }
    printf("\\n");
}

int main(void)
{
    int choice, value;

    do
    {
        printf("\\n1.Enqueue  2.Dequeue  3.Display  0.Exit\\n");
        printf("Enter choice: ");
        scanf("%d", &choice);

        switch (choice)
        {
            case 1:
                printf("Enter value: ");
                scanf("%d", &value);
                enqueue(value);
                break;
            case 2:
                dequeue();
                break;
            case 3:
                display();
                break;
            case 0:
                printf("Exiting.\\n");
                break;
            default:
                printf("Invalid choice.\\n");
        }
    } while (choice != 0);

    return 0;
}

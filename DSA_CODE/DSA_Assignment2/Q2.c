#include <stdio.h>
#define SIZE 5

int queue[SIZE];
int front = 0;
int rear = 0;   /* Points to the next free position. */

int is_empty(void)
{
    return front == rear;
}

int is_full(void)
{
    return rear == SIZE;
}

void enqueue(int value)
{
    if (is_full())
    {
        printf("Queue is full.\\n");
        return;
    }

    queue[rear] = value;
    rear++;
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
    front++;
}

void display(void)
{
    int i;

    if (is_empty())
    {
        printf("Queue is empty.\\n");
        return;
    }

    printf("Queue: ");
    for (i = front; i < rear; i++)
        printf("%d ", queue[i]);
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

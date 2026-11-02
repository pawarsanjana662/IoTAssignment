#include<stdio.h>
#define SIZE 6

int linearsearch(int arr[SIZE], int key);

int main()
{

int arr[SIZE] = {22, 20, 55,22, 66, 22};

int key = 22;

int index = linearsearch(arr, key);

printf("Last occurence of index : %d ", index);

return 0;

}

 int linearsearch(int arr[SIZE], int key)
{

 int index = -1;

for (int i = 0; i < SIZE; i++)
{
if(arr[i] == key)
{

 index = i;
}
}
 return index;
} 

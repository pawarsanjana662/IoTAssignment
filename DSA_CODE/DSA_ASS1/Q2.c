#include<stdio.h>
#include<string.h>
#define SIZE 4
struct employee
{
int empid;
char name[20];
};

int main()
{


struct employee e[4];

for(int i = 0; i < 4; i++)
{

 printf("Enter the name of employee : ");
scanf("%s", e[i].name);
printf("Enter the id of employee : ");
scanf("%d", &e[i].empid);
}

 int ch;
  switch(ch)
    {
        case 1:
        {
            char key_name[20];
            int found = 0;

            printf("Enter employee name to search: ");
            scanf("%19s", key_name);

            // Linear Search by name
            for(int i = 0; i < SIZE; i++)
            {
                if(strcmp(e[i].name, key_name) == 0)
                {
                    printf("\nEmployee Found!\n");
                    printf("ID   : %d\n", e[i].empid);
                    printf("Name : %s\n", e[i].name);

                    found = 1;
                    break;
                }
            }

            if(found == 0)
                printf("Employee Not Found!\n");

            break;
        }

        case 2:
        {
            int key_id;
            int found = 0;

            printf("Enter employee ID to search: ");
            scanf("%d", &key_id);

            // Linear Search by employee ID
            for(int i = 0; i < SIZE; i++)
            {
                if(e[i].empid == key_id)
                {
                    printf("\nEmployee Found!\n");
                    printf("ID   : %d\n", e[i].empid);
                    printf("Name : %s\n", e[i].name);

                    found = 1;
                    break;
                }
            }

            if(found == 0)
                printf("Employee Not Found!\n");

            break;
        }

        default:
            printf("Invalid Choice!\n");
    }

    return 0;
}

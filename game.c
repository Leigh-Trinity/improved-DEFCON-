#include<stdio.h>
#include<string.h>

int main(int argc,char *argv[])
{
	int z = 0;
	char buffer[50];

	strcpy(buffer,argv[1]);

	if(z>0)
	printf("You have completed this challenge!! z is overwritten with :0x%x\n",z);
	else
	printf("You suck! X still : %d\n",z);
	return 0;




}

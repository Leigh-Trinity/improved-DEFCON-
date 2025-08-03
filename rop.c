#include <stdio.h>
#include <string.h>

void rop1() { printf("FAFO!\n"); }
void rop2() { printf("lulz !\n"); }
void rop3() { printf("bye !\n"); }

void vulnerable(char* input) {
    char buffer[20];
    strcpy(buffer, input);
}

int main(int argc, char** argv) {
    vulnerable(argv[1]);
    return 0;
}
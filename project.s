.intel_syntax noprefix
.global main


main:
    push rbp
    mov rbp, rsp
    mov DWORD PTR [rbp-4], 4
    mov DWORD PTR [rbp-8], 2
    mov edx, DWORD PTR [rbp-4]
    mov eax, DWORD PTR [rbp-8]
    imul eax, edx
    mov DWORD PTR [rbp-12], eax
    mov eax, DWORD PTR [rbp-12]
    mov DWORD PTR [rbp-8], eax
    mov eax, DWORD PTR [rbp-4]
    cmp eax, DWORD PTR [rbp-8]
    jle .L2
    mov edx, DWORD PTR [rbp-4]
    mov eax, DWORD PTR [rbp-4]
    add eax, edx
    mov DWORD PTR [rbp-12], eax
    jmp .L3
.L2:
    mov eax, DWORD PTR [rbp-4]
    cmp eax, DWORD PTR [rbp-8]
    jge .L4
    mov DWORD PTR [rbp-12], 2
    jmp .L3
.L4:
    mov DWORD PTR [rbp-12], 10
    jmp .L3
.L3:
    mov eax, DWORD PTR [rbp-12]

    pop rbp
    ret
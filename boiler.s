.intel_syntax noprefix
.global main
    main:
        push rbp
        mov rbp, rsp
        [REPLACE]
        pop rbp
        ret
symbols = dict()
conditionals = {'if', 'else'}
label_num = 1

def symbol_lookup(op1, op2):
    op1 = symbols[op1] if op1 in symbols else op1
    op2 = symbols[op2] if op2 in symbols else op2
    return op1, op2

def conditional_statement(words):
    comparator_list = {
        '>' : "jle",
        '<' : "jge",
        '>=' : "jl",
        '<=' : 'jg',
        '==' : 'jne',
        '!=' : 'je'
    }
    operand_1, operand_2 = symbol_lookup(words[1], words[3])
    comparator = comparator_list[words[2]]
    print(f"    cmp eax, {operand_2}")
    return comparator

def logic_block(start, lines):
    print("called")
    num_conds = 0
    while True:
        words = lines[start+2*num_conds].split()
        num_conds += 1
        if words[0] not in conditionals:
            break

    words = lines[start].split()
 
    """ 
    if a > b
        mov     eax, DWORD PTR [rbp-4]
        cmp     eax, DWORD PTR [rbp-8]
        jle     .L2
    """
    pass

def assignment(words):
    if len(words) == 3: 
        output = simple_assignment(words)
    else:
        output = complex_assignment(words)
    return output

def simple_assignment(words):
    variable = words[0]
    operand = words[2][:-1]
    if operand in symbols:
        output = f"    mov eax, {symbols[operand]}\n    mov {symbols[variable]}, eax\n"
    else:
        output = f"    mov {symbols[variable]}, {operand}\n"
    print(output)
    return output

def complex_assignment(words):
    op_list = {
        '+' : 'add',
        '-' : 'sub',
        '*' : 'imul'
    }
    variable = symbols[words[0]]
    operator = op_list[words[3]]
    operand_1, operand_2 = symbol_lookup( words[2], words[4][:-1])

    output = f"    mov edx, {operand_1}\n    mov eax, {operand_2}\n    {operator} eax, edx\n    mov {variable}, eax\n"
    print(output)
    return output

with open("input.txt", "r") as src:
    lines = src.readlines()
    for line in lines: 
        line = line.strip()
    i = 0
    output = []
    for _ in range(len(lines)):
        if i >= len(lines): break

        line = lines[i]
        print(line)
        if len(line) == 0: # pass over blank lines
            i += 1
            continue 

        words = line.split() # break each line into words
        if len(words) == 0:
            i += 1 
            continue

        if words[0] in conditionals:  
            print(f"before: {i}")
            i = logic_block(i,lines)
            print(f"after: {i}")
            continue

        if words[0] not in symbols: 
            symbols[words[0]] = f"DWORD PTR [rbp-{(len(symbols)+1)*4}]"
        output.append(assignment(words))
        print(output)
        i += 1
    res = "".join(output)
    print(res)
    with open("project.s", "w") as file:
        file.write(".intel_syntax noprefix\n.global main\n\n\nmain:\n    push rbp\n    mov rbp, rsp\n")
        file.write(res)
        file.write("    pop rbp\n    ret")

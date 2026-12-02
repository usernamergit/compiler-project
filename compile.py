symbols = dict()
conditionals = {'if', 'else'}
labels = 2

def symbol_lookup(op1, op2):
    op1 = symbols[op1] if op1 in symbols else op1
    op2 = symbols[op2] if op2 in symbols else op2
    return op1, op2

def logic_block(i, lines):
    
    comparator_list = {
        '>' : "jle",
        '<' : "jge",
        '>=' : "jl",
        '<=' : 'jg',
        '==' : 'jne',
        '!=' : 'je'
    }
    #operand_1, operand_2  = symbol_lookup(words[1], words[3])
    #comparator = comparator_list[words[2]]
    """ 
    if a > b
        mov     eax, DWORD PTR [rbp-4]
        cmp     eax, DWORD PTR [rbp-8]
        jle     .L2
    """
    pass

def simple_assignment(words):
    variable = words[0]
    operand = words[2][:-1]
    if operand in symbols:
        print(f"mov eax, {symbols[operand]}")
        print(f"mov {symbols[variable]}, eax")
    else:
        print(f"mov {symbols[words[0]]}, {operand}")
    return

def complex_assignment(words):
    op_list = {
        '+' : 'add',
        '-' : 'sub',
        '*' : 'imul'
    }
    variable = symbols[words[0]]
    operator = op_list[words[3]]
    operand_1, operand_2 = symbol_lookup( words[2], words[4][:-1])

    print(f"mov edx, {operand_1}")
    print(f"mov eax, {operand_2}")
    print(f"{operator} eax, edx")
    print(f"mov {variable}, eax")
    return 

with open("input.txt", "r") as src:
    lines = src.readLines()
    for line in lines: 
        line = line.strip()
    i = 0
    for _ in range(len(lines)):
        if i >= len(lines): break

        line = lines[i]
        if len(line) == 0: # pass over blank lines
            i += 1
            continue 

        words = line.split() # break each line into words
        if words[0] in conditionals:  
            i = logic_block(i,lines)
            continue

        if words[0] not in symbols: 
            symbols[words[0]] = f"DWORD PTR [rbp-{(len(symbols)+1)*4}]"
        if len(words) == 3:
            simple_assignment(words)
        if len(words) == 5: 
            complex_assignment(words)
        i += 1 
print(symbols)

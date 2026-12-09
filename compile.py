
symbols = dict()
conditionals = {'if', 'else'}
comparator_list = {
    '>' : "jle",
    '<' : "jge",
    '>=' : "jl",
    '<=' : 'jg',
    '==' : 'jne',
    '!=' : 'je'
}
label_num = 1

def symbol_lookup(op1, op2):
    op1 = symbols[op1] if op1 in symbols else op1
    op2 = symbols[op2] if op2 in symbols else op2
    return op1, op2

def conditional_statement(words):
    
    operand_1, operand_2 = symbol_lookup(words[1], words[3])
    comparator = comparator_list[words[2]]
    print(f"    cmp eax, {operand_2}")
    return comparator

def logic_block(start, lines):
    print("called")

    linesUsed = 0
    index = start
    
    output = ""
    # assumes this is the first conditional

    break_label = -1

    while True:
        words = lines[index].split()
        curr_label = -1

        hasIf = False

        if 'if' in words:
            hasIf = True
            offset = 0
            if 'else' in words:
                offset += 1
            jumpCondition = comparator_list[words[2+offset]]
            operand_1, operand_2 = symbol_lookup( words[1+offset], words[3+offset])
            
            output += f"    mov eax, {operand_1}\n    cmp eax, {operand_2}\n"
            
            global label_num
            label_num += 1
            curr_label = label_num

            if (break_label < 0):
                label_num += 1
                break_label = label_num

            output += f"    {jumpCondition} .L{curr_label}\n"

        index += 1
        words = lines[index].split()

        output += assignment(words)

        output += f"    jmp .L{break_label}\n"

        if hasIf:
            output += f".L{curr_label}:\n"

        if (len(lines[index]) <= index + 1):
            break
        else:
            words = lines[index + 1].split()
            # If we don't have an else if or and else, we are done
            if 'else' not in words:
                output += f".L{break_label}:\n"
                break
        index += 1

            
    



    print(output)

    return start + (index - start + 1), output

    words = lines[start].split()

    print(words)
 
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
    operand = words[2]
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
    operand_1, operand_2 = symbol_lookup( words[2], words[4])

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
            i, logic_output = logic_block(i,lines)
            print(f"after: {i}")
            output.append(logic_output)
            continue

        if 'return' in words:
            operand = words[1]
            thing = symbol_lookup(operand, operand)
            output += f"    mov eax, {thing[0]}\n"
            output += "\n"
            i += 1 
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

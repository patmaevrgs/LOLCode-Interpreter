# Barrientos, John Paul
# Santos, Pamela Joy
# Vargas, Patricia Mae

# Dictionary to store variables
variables = {}

# List to store the result of the program
result = []

arithmetic_operation = ['SUM OF', 'DIFF OF', 'PRODUKT OF', 'QUOSHUNT OF', 'MOD OF', 'BIGGR OF', 'SMALLR OF']

boolean_operation = ['BOTH OF', 'EITHER OF', 'WON OF', 'NOT', 'ALL OF', 'ANY OF']

comparison_operation = ['BOTH SAEM', 'DIFFRINT']
comparison_operation2 = ['SMALLR OF', 'BIGGR OF']

# Function to find the class of a specific lexeme
def findLexemeClass(lexemes, lexemeClass, toFind):
    for i in range(len(lexemes)):
        for j in range(len(lexemes[i])):
            if lexemes[i][j] == toFind:
                return lexemeClass[i][j]

def handle_arithmetic(operation, variable, op1, op2, op1_class, op2_class):
    global variables

    if operation == 'SUM OF':
        if op1_class == 'NUMBR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = int(op1) + int(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = float(op1) + float(op2)
        elif op1_class == 'NUMBR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = int(op1) + float(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = float(op1) + int(op2)

    elif operation == 'DIFF OF':
        if op1_class == 'NUMBR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = int(op1) - int(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = float(op1) - float(op2)
        elif op1_class == 'NUMBR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = int(op1) - float(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = float(op1) - int(op2)

    elif operation == 'PRODUKT OF':
        if op1_class == 'NUMBR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = int(op1) * int(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = float(op1) * float(op2)
        elif op1_class == 'NUMBR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = int(op1) * float(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = float(op1) * int(op2)

    elif operation == 'QUOSHUNT OF':
        if op1_class == 'NUMBR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = int(op1) / int(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = float(op1) / float(op2)
        elif op1_class == 'NUMBR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = int(op1) / float(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = float(op1) / int(op2)

    elif operation == 'MOD OF':
        if op1_class == 'NUMBR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = int(op1) % int(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = float(op1) % float(op2)
        elif op1_class == 'NUMBR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = int(op1) % float(op2)
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = float(op1) % int(op2)

    elif operation == 'BIGGR OF':
        if op1_class == 'NUMBR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = max(int(op1), int(op2))
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = max(float(op1), float(op2))
        elif op1_class == 'NUMBR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = max(int(op1), float(op2))
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = max(float(op1), int(op2))

    elif operation == 'SMALLR OF':
        if op1_class == 'NUMBR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = min(int(op1), int(op2))
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = min(float(op1), float(op2))
        elif op1_class == 'NUMBR Literal' and op2_class == 'NUMBAR Literal':
            variables[variable] = min(int(op1), float(op2))
        elif op1_class == 'NUMBAR Literal' and op2_class == 'NUMBR Literal':
            variables[variable] = min(float(op1), int(op2))

def handle_boolean(operation, variable, op1, op2, op1_class, op2_class):
    global variables, error

    answer = None
    # Function to implicitly typecast operands
    def implicit_typecast(value, value_class):
        if value_class == 'NUMBR Literal':
            return True if int(value) != 0 else False
        elif value_class == 'NUMBAR Literal':
            return True if float(value) != 0.0 else False
        elif value_class == 'YARN Literal':
            return True if value != '' else False
        else:
            return value

    if op1_class != 'TROOF Literal':
        op1 = implicit_typecast(op1, op1_class)

    if operation != 'NOT':
        if op2_class != 'TROOF Literal':
            op2 = implicit_typecast(op2, op2_class)

    if op1 == 'WIN':
        op1 = True
    elif op1 == 'FAIL':
        op1 = False
    
    if op2 == 'WIN':
        op2 = True
    elif op2 == 'FAIL':
        op2 = False

    if operation == 'BOTH OF':
        answer = op1 and op2
    elif operation == 'EITHER OF':
        answer = op1 or op2
    elif operation == 'WON OF':
        answer = (op1 or op2) and (not op1 or not op2)
    elif operation == 'NOT':
        answer = not op1

    variables[variable] = 'WIN' if answer else 'FAIL'

def handle_comparison(operation, variable, op1, op2):
    global variables
    answer = None

    if operation == 'BOTH SAEM':
        if op1 == op2:
            answer = True
        else:
            answer = False

    elif operation == 'DIFFRINT':
        if op1 != op2:
            answer = True
        else:
            answer = False

    if answer is True:
        variables[variable] = 'WIN'
    else:
        variables[variable] = 'FAIL'

    return answer

def handle_operation(operation, variable, op1, op2, op1_class, op2_class):
    global variables, error

    if operation == 'NOT':
        if op1 in variables:
            op1 = variables[op1]
            try:
                op1 = int(op1)
                op1_class = 'NUMBR Literal'
            except ValueError:
                try:
                    op1 = float(op1)
                    op1_class = 'NUMBAR Literal'
                except ValueError:
                    op1_class = 'TROOF Literal'
        handle_boolean(operation, variable, op1, op2, op1_class, op2_class)
    else:
        if op1 in variables:
            op1 = variables[op1]
            try:
                op1 = int(op1)
                op1_class = 'NUMBR Literal'
            except ValueError:
                try:
                    op1 = float(op1)
                    op1_class = 'NUMBAR Literal'
                except ValueError:
                    op1_class = 'TROOF Literal'
        if op2 in variables:
            op2 = variables[op2]
            try:
                op2 = int(op2)
                op2_class = 'NUMBR Literal'
            except ValueError:
                try:
                    op2 = float(op2)
                    op2_class = 'NUMBAR Literal'
                except ValueError:
                    op2_class = 'TROOF Literal'

        if operation in arithmetic_operation:
            if op1_class != 'TROOF Literal' and op2_class != 'TROOF Literal':
                handle_arithmetic(operation, variable, op1, op2, op1_class, op2_class)
            else:
                result.append('SYNTAX ERROR: Value is not a NUMBR or NUMBAR')
                error = True
        elif operation in boolean_operation:
            handle_boolean(operation, variable, op1, op2, op1_class, op2_class)
        elif operation in comparison_operation:
            if op1_class == op2_class:
                if op1_class == 'NUMBR Literal':
                    op1 = int(op1)
                    op2 = int(op2)
                elif op1_class == 'NUMBAR Literal':
                    op1 = float(op1)
                    op2 = float(op2)
                handle_comparison(operation, variable, op1, op2)
            else:
                result.append("SYNTAX ERROR: Comparison of two different types")
                error = True

    return(variables[variable])

def handle_nested_operation(lcopy, lexemes, index, start_index):
    global operation_index, variables, error

    for i in range(len(operation_index) - start_index, -1, -1):
        operation = lexemes[index][operation_index[i]]
        op1 = lcopy[index][operation_index[i] + 1]
        op2 = lcopy[index][operation_index[i] + 3]

        num_to_pop = 3 if operation != 'NOT' else 1

        if op1 == '"':
            if lcopy[index][operation_index[i] + 3] == '"':
                op1 = lcopy[index][operation_index[i] + 2]
                op2 = lcopy[index][operation_index[i] + 5]
                num_to_pop = 5
                if op2 == '"':
                    if lcopy[index][operation_index[i] + 7] == '"':
                        op2 = lcopy[index][operation_index[i] + 6]
                        num_to_pop = 7
                    else:
                        result.append("SYNTAX ERROR: String delimiter must have a pair")
                        error = True
            else:
                result.append("SYNTAX ERROR: String delimiter must have a pair")
                error = True
        elif op2 == '"':
            if lcopy[index][operation_index[i] + 5] == '"':
                op2 = lcopy[index][operation_index[i] + 4]
                num_to_pop = 5
            else:
                result.append("SYNTAX ERROR: String delimiter must have a pair")
                error = True

        # if op1 in variables:
        #     op1 = variables[op1]
        # if op2 in variables:
        #     op2 = variables[op2]
                
        if op1 == 'WIN':
            op1 == 1
        elif op1 == 'FAIL':
            op1 == 0

        try: 
            op1 = int(op1)
            op1_class = 'NUMBR Literal'
        except ValueError:
            try:
                op1 = float(op1)
                op1_class = 'NUMBAR Literal'
            except ValueError:
                op1_class = 'TROOF Literal'

        if op2 == 'WIN':
            op2 == 1
        elif op2 == 'FAIL':
            op2 == 0
        
        try:
            op2 = int(op2)
            op2_class = 'NUMBR Literal'
        except ValueError:
            try:
                op2 = float(op2)
                op2_class = 'NUMBAR Literal'
            except ValueError:
                op2_class = 'TROOF Literal'

        value = handle_operation(operation, 'IT', op1, op2, op1_class, op2_class)
        while num_to_pop > 0:
            lcopy[index].pop(operation_index[i] + 1)
            num_to_pop -= 1

        lcopy[index][operation_index[i]] = str(value)

# Parser function to interpret and execute the LOLCODE
def parser(lexemes, lexemeClass):
    global variables, result, error, operation_index, lcopy
    variables = {'IT': 18}
    result = []
    lcopy = lexemes.copy()

    literalList = ['YARN Literal', 'TROOF Literal', 'NUMBR Literal', 'NUMBAR Literal']

    skip = False    # Flag for if-else
    switch = False  # Flag for switch
    error = False   # Flag for error
    gtfo = False    # Flag for break
    if_stack = []   # Stack to track nested if-else statements
    operation_index = []
    execute_block = False
    indentation_level = 0
    switch_expression = None
    current_literal = None
    execute_case_block = False
    case_block_indentation_level = 0

    in_for = False
    for_struct = None

    functions = {}
    current_function = None

    # If the code does not start with HAI
    if lexemes[0][0] != "HAI":
        result.append("SYNTAX ERROR: Expected HAI")
        return

    x = 1
    while x < len(lexemes):
        current_lexeme = lexemes[x][0]
        current_lexeme_class = lexemeClass[x][0]

        if skip is False and error is False and gtfo is False or in_for:
            # If the code does not end with KTHXBYE
            if lexemes[-1][0] != 'KTHXBYE':
                result.append("SYNTAX ERROR: Expected KTHXBYE")
                break

            # GIMMEH option
            elif current_lexeme == 'GIMMEH':
                user_input = input("Input: ")
                variables[lexemes[x][1]] = user_input

            # VISIBLE/to print
            elif lexemes[x][0] == 'VISIBLE':
                if len(lexemes[x]) == 2:

                    # If variable or IT, print value
                    if lexemeClass[x][1] == 'Identifier' or lexemeClass[x][1] == 'Temporary Variable':
                        if lexemes[x][1] in variables:
                            result.append(variables[lexemes[x][1]])
                        else:
                            result.append(f"SYNTAX ERROR: Variable {lexemes[x][1]} does not exist")
                            error = True
                    else:
                        result.append(lexemes[x][1])

                elif len(lexemes[x]) > 2 and lexemes[x][1] in (arithmetic_operation + boolean_operation + comparison_operation):
                    for i in range(len(lexemes[x])):
                        if lexemes[x][i] in (arithmetic_operation + boolean_operation + comparison_operation):
                            operation_index.append(i)
                    
                    if len(operation_index) == 1:
                        operation = lexemes[x][operation_index[0]]
                        op1 = lexemes[x][operation_index[0] + 1]
                        if len(lexemes[x]) > 3:
                            op2 = lexemes[x][operation_index[0] + 3]
                        op1_class = findLexemeClass(lexemes, lexemeClass, op1)
                        op2_class = findLexemeClass(lexemes, lexemeClass, op2)
                        value = handle_operation(operation, 'IT', op1, op2, op1_class, op2_class)
                        operation_index.clear()
                        if not error:
                            result.append(str(value))

                    elif len(operation_index) > 1:
                        index = x
                        handle_nested_operation(lcopy, lexemes, index, 1)
                        if not error:
                            result.append(str(variables['IT']))
                        operation_index.clear()

                else:
                    string = ''
                    skip_iterations = 0
                    for y in range(len(lexemes[x]) - 1):
                        y = y + 1

                        if skip_iterations > 0:
                            skip_iterations -= 1
                            continue

                        if lexemes[x][y] in (arithmetic_operation + boolean_operation + comparison_operation):
                            operation_index.append(y)
                    
                        if len(operation_index) == 1:
                            operation = lexemes[x][operation_index[0]]
                            op1 = lexemes[x][operation_index[0] + 1]
                            if len(lexemes[x]) > 3:
                                op2 = lexemes[x][operation_index[0] + 3]
                            op1_class = findLexemeClass(lexemes, lexemeClass, op1)
                            op2_class = findLexemeClass(lexemes, lexemeClass, op2)
                            value = handle_operation(operation, 'IT', op1, op2, op1_class, op2_class)
                            operation_index.clear()
                            if not error:
                                string = string + str(value)
                                skip_iterations = 3
                            continue

                        elif len(operation_index) > 1:
                            index = x
                            handle_nested_operation(lcopy, lexemes, index, y)
                            string = string + str(variables['IT'])
                            operation_index.clear()

                        elif lexemeClass[x][y] == 'YARN Literal':
                            string = string + str(lexemes[x][y])

                        elif lexemeClass[x][y] == 'NUMBR Literal':
                            string = string + str(int(lexemes[x][y]))

                        elif lexemeClass[x][y] == 'NUMBAR Literal':
                            string = string + str(float(lexemes[x][y]))

                        elif lexemeClass[x][y] == 'TROOF Literal':
                            string = string + str(lexemes[x][y])

                        elif lexemeClass[x][y] == 'Identifier':
                            if lexemes[x][y] in variables:
                                string = string + str(variables[lexemes[x][y]])   

                    result.append(string)

            # I HAS A statement
            elif current_lexeme == 'I HAS A':
                if len(lexemes[x]) == 2:
                    variables[lexemes[x][1]] = 'NOOB'

                elif len(lexemes[x]) == 4:
                    if lexemes[x][2] == 'ITZ':
                        if lexemeClass[x][3] in literalList:
                            variables[lexemes[x][1]] = lexemes[x][3]

                        elif lexemeClass[x][3] == 'Temporary Variable':
                            variables[lexemes[x][1]] = variables['IT']

                        elif lexemeClass[x][3] == 'Identifier':
                            variables[lexemes[x][1]] = variables[lexemes[x][3]]

                        else:
                            result.append("SYNTAX ERROR: Invalid initialization in I HAS A statement")
                            error = True
                    else:
                        result.append("SYNTAX ERROR: Invalid I HAS A statement")
                        error = True

                elif len(lexemes[x]) == 6:
                    if lexemeClass[x][3] == 'String Delimiter' and lexemeClass[x][5] == 'String Delimiter':
                        variables[lexemes[x][1]] = lexemes[x][4]

                elif len(lexemes[x]) == 5 or len(lexemes[x]) >= 7:
                    for i in range(len(lexemes[x])):
                        if lexemes[x][i] in (arithmetic_operation + boolean_operation + comparison_operation):
                            operation_index.append(i)

                        if len(operation_index) == 1:
                            operation = lexemes[x][operation_index[0]]
                            op1 = lexemes[x][operation_index[0] + 1]
                            if len(lexemes[x]) > 5:
                                op2 = lexemes[x][operation_index[0] + 3]
                            op1_class = findLexemeClass(lexemes, lexemeClass, op1)
                            op2_class = findLexemeClass(lexemes, lexemeClass, op2)
                            value = handle_operation(operation, 'IT', op1, op2, op1_class, op2_class)
                            operation_index.clear()
                            variables[lexemes[x][1]] = value

                        elif len(operation_index) > 1:
                            index = x
                            handle_nested_operation(lcopy, lexemes, index, 3)
                            operation_index.clear()
                            variables[lexemes[x][1]] = variables['IT']

            # R operation
            elif current_lexeme_class == 'Temporary Variable' or current_lexeme_class == 'Identifier':
                if len(lexemes[x]) == 3:
                    if lexemes[x][1] == 'R' and lexemeClass[x][2] in literalList:
                        variables[current_lexeme] = lexemes[x][2]
                    elif lexemes[x][1] == 'R' and lexemeClass[x][2] in variables:
                        variables[current_lexeme] = variables[lexemes[x][2]]

                if len(lexemes[x]) == 5:
                    if lexemes[x][1] == 'R' and lexemeClass[x][3] in literalList:
                        variables[current_lexeme] = lexemes[x][3]
                    elif lexemes[x][1] == 'R' and lexemeClass[x][2] == 'MAEK':
                        var = variables[lexemes[x][3]]
                        if (lexemes[x][4] + ' Literal') in literalList:
                            if lexemes[x][4] == 'NUMBR':
                                try:
                                    variables[current_lexeme] = int(var)
                                except ValueError:
                                    result.append("SYNTAX ERROR: Value cannot be casted")
                                    error = True
                            elif lexemes[x][4] == 'NUMBAR':
                                try:
                                    variables[current_lexeme] = float(var)
                                except ValueError:
                                    result.append("SYNTAX ERROR: Value cannot be casted")
                                    error = True
                            elif lexemes[x][4] == 'YARN':
                                try:
                                    variables[current_lexeme] = str(round(var, 2))
                                except TypeError:
                                    try:
                                        variables[current_lexeme] = str(var)
                                    except ValueError:
                                        result.append("SYNTAX ERROR: Value cannot be casted")
                                        error = True
                            elif lexemes[x][4] == 'TROOF':
                                vclass = findLexemeClass(lexemes, lexemeClass, variables[lexemes[x][3]])
                                if vclass in ['YARN Literal', 'TROOF Literal'] and variables[current_lexeme] in ['WIN', 'FAIL']:
                                    lexemeClass[x][0] = 'TROOF Literal'
                                else:
                                    result.append("SYNTAX ERROR: Value cannot be casted")
                                    error = True
                        else:
                            result.append("SYNTAX ERROR: Invalid literal")
                            error = True

                if len(lexemes[x]) == 4 or len(lexemes[x]) >= 6:
                    if lexemes[x][1] == 'R':
                        for i in range(len(lexemes[x])):
                            if lexemes[x][i] in (arithmetic_operation + boolean_operation + comparison_operation):
                                operation_index.append(i)

                        if len(operation_index) == 1:
                            operation = lexemes[x][operation_index[0]]
                            op1 = lexemes[x][operation_index[0] + 1]
                            if len(lexemes[x]) > 4:
                                op2 = lexemes[x][operation_index[0] + 3]
                            op1_class = findLexemeClass(lexemes, lexemeClass, op1)
                            op2_class = findLexemeClass(lexemes, lexemeClass, op2)
                            value = handle_operation(operation, 'IT', op1, op2, op1_class, op2_class)
                            operation_index.clear()
                            variables[current_lexeme] = value

                        elif len(operation_index) > 1:
                            index = x
                            handle_nested_operation(lcopy, lexemes, index, 2)
                            operation_index.clear()
                            variables[lexemes[x][1]] = variables['IT']

            # Operations
            if current_lexeme in (arithmetic_operation + boolean_operation + comparison_operation):
                for i in range(len(lexemes[x])):
                    if lexemes[x][i] in (arithmetic_operation + boolean_operation + comparison_operation):
                        operation_index.append(i)

                    if len(operation_index) == 1:
                        operation = lexemes[x][operation_index[0]]
                        op1 = lexemes[x][operation_index[0] + 1]
                        if len(lexemes[x]) > 2:
                            op2 = lexemes[x][operation_index[0] + 3]
                        op1_class = findLexemeClass(lexemes, lexemeClass, op1)
                        op2_class = findLexemeClass(lexemes, lexemeClass, op2)
                        value = handle_operation(operation, 'IT', op1, op2, op1_class, op2_class)
                        operation_index.clear()

                    elif len(operation_index) > 1:
                        index = x
                        handle_nested_operation(lcopy, lexemes, index, 0)
                        result.append(str(variables['IT']))
                        operation_index.clear()

            # Typecasting
            elif current_lexeme == 'MAEK':
                var = variables[lexemes[x][1]]
                if (lexemes[x][2] + ' Literal') in literalList:
                    if lexemes[x][2] == 'NUMBR':
                        try:
                            variables['IT'] = int(var)
                        except ValueError:
                            result.append("SYNTAX ERROR: Value cannot be casted")
                            error = True
                    elif lexemes[x][2] == 'NUMBAR':
                        try:
                            variables['IT'] = float(var)
                        except ValueError:
                            result.append("SYNTAX ERROR: Value cannot be casted")
                            error = True
                    elif lexemes[x][2] == 'YARN':
                        try:
                            variables['IT'] = str(round(var, 2))
                        except TypeError:
                            try:
                                variables['IT'] = str(var)
                            except ValueError:
                                result.append("SYNTAX ERROR: Value cannot be casted")
                                error = True
                else:
                    result.append("SYNTAX ERROR: Invalid literal")
                    error = True
            
            elif current_lexeme_class == 'Temporary Variable' or current_lexeme_class == 'Identifier':
                if lexemes[x][1] == 'IS NOW A':
                    var = variables[current_lexeme]
                    if var == 'WIN':
                        var = 1
                    elif var == 'FAIL':
                        var = 0
                    if (lexemes[x][2] + ' Literal') in literalList:
                        if lexemes[x][2] == 'NUMBR':
                            try:
                                variables[current_lexeme] = int(var)
                            except ValueError:
                                result.append("SYNTAX ERROR: Value cannot be casted")
                                error = True
                        elif lexemes[x][2] == 'NUMBAR':
                            try:
                                variables[current_lexeme] = float(var)
                            except ValueError:
                                result.append("SYNTAX ERROR: Value cannot be casted")
                                error = True
                        elif lexemes[x][2] == 'YARN':
                            try:
                                variables[current_lexeme] = str(round(var, 2))
                            except TypeError:
                                try:
                                    variables[current_lexeme] = str(var)
                                except ValueError:
                                    result.append("SYNTAX ERROR: Value cannot be casted")
                                    error = True
                        elif lexemes[x][2] == 'TROOF':
                            vclass = findLexemeClass(lexemes, lexemeClass, variables[current_lexeme])
                            if vclass in ['YARN Literal', 'TROOF Literal'] and variables[current_lexeme] in ['WIN', 'FAIL']:
                                lexemeClass[x][0] = 'TROOF Literal'
                            else:
                                result.append("SYNTAX ERROR: Value cannot be casted")
                                error = True
                    else:
                        result.append("SYNTAX ERROR: Invalid literal")
                        error = True

            # IF-ELSE condition
            elif current_lexeme == 'O RLY?':
                if_stack.append(current_lexeme)

                condition = lexemes[x + 1][0]

                # Evaluate the condition
                if condition == 'YA RLY' and variables.get('IT') == 'WIN':
                    execute_block = True  # Execute the YA RLY block
                elif condition == 'NO WAI' and variables.get('IT') == 'FAIL':
                    execute_block = False  # Execute the NO WAI block

            # Execute the block if the condition is true
            elif current_lexeme == 'YA RLY' and execute_block:
                indentation_level += 1
                # Execute the YA RLY block

            # Execute the block if the condition is false
            elif current_lexeme == 'NO WAI' and not execute_block:
                indentation_level += 1
                # Execute the NO WAI block

            # Skip the indented lines
            elif indentation_level > 0:
                skip = True

            # Comment (BTW)
            elif current_lexeme == 'BTW':
                comment = ' '.join(lexemes[x][1:])
                result.append(f"COMMENT: {comment}")

            # Switch Case
            elif current_lexeme == 'WTF?':
                switch_expression = variables.get('IT')
                switch = True

            # Case block
            elif current_lexeme == 'OMG':
                if switch and switch_expression == lexemes[x][1]:
                    execute_case_block = True
                    case_block_indentation_level = indentation_level
                else:
                    # result.append("SYNTAX ERROR: OMG without WTF?")
                    # error = True
                    skip = True  # Skip the lines until OIC if switch is active

            # Stopper
            elif current_lexeme == 'GTFO':
                if switch and execute_case_block:
                    skip = False  # Stop skipping lines
                    execute_case_block = False

            # Default case
            elif current_lexeme == 'OMGWTF':
                if switch and not execute_case_block:
                    execute_case_block = True
                    case_block_indentation_level = indentation_level

            # Case block content
            elif indentation_level > case_block_indentation_level:
                if execute_case_block:
                    # Process case block content here
                    result.append("VISIBLE " + lexemes[x][1])
                    execute_case_block = False
                else:
                    skip = True  # Skip the lines until OIC if switch is active

            # Closing switch-case block
            elif current_lexeme == 'OIC':
                switch = False

            elif current_lexeme_class == "Loop Ending Statement":
                in_for = False

            elif in_for:
                a = for_struct["a"]
                b = for_struct["b"]

                if a in variables:
                    a = variables[a]
                    try:
                        a = int(a)
                        op1_class = 'NUMBR Literal'
                    except ValueError:
                        try:
                            a = float(a)
                            op1_class = 'NUMBAR Literal'
                        except ValueError:
                            op1_class = 'TROOF Literal'

                if b in variables:
                    b = variables[b]
                    try:
                        b = int(b)
                        op2_class = 'NUMBR Literal'
                    except ValueError:
                        try:
                            b = float(b)
                            op2_class = 'NUMBAR Literal'
                        except ValueError:
                            op2_class = 'TROOF Literal'

                op2 = for_struct.get("op2", None)
                res = handle_comparison(for_struct["op"], for_struct["res"], a, b)
                if res is True:
                    x = for_struct["last_pointer"]
                    continue

                b += for_struct["inc"]
                variables[for_struct["a"]] = a
                variables[for_struct["b"]] = b
                x = for_struct["orig_pointer"]

            elif current_lexeme_class == "Loop Starting Statement":
                in_for = True
                for_struct = {}

                if findLexemeClass(lexemes, lexemeClass, lexemes[x][1]) != "Identifier":
                    error = True
                    result.append("SYNTAX ERROR: Unexpected variable after IM IN YR")

                for_var = lexemes[x][1]
                for_struct["res"] = "for_res_" + for_var
                variables[for_struct["res"]] = 0

                for_it_inc = 1
                it_op = findLexemeClass(lexemes, lexemeClass, lexemes[x][2])
                if it_op == "Increment":
                    for_it_inc = 1
                elif it_op == "Decrement":
                    for_it_inc = -1
                else:
                    error = True
                    result.append("SYNTAX ERROR: Expected 'UPPIN YR' or 'NERFIN YR'")

                for_struct["inc"] = for_it_inc
                for_struct["orig_pointer"] = x

                op = lexemes[x][5]
                if op not in comparison_operation:
                    result.append("SYNTAX ERROR: Expected 'BOTH SAEM' or 'DIFFRINT'")
                    error = True

                if len(lexemes[x]) >= 8:
                    op2 = lexemes[x][8]
                    if op2 not in comparison_operation2:
                        result.append("SYNTAX ERROR: Expected 'SMALLR OF'")
                        error = True
                    for_struct["op2"] = op2

                for_struct["op"] = op
                for_struct["a"] = lexemes[x][len(lexemes[x])-1]
                for_struct["b"] = lexemes[x][6]

                for xx in range(x, len(lexemes)):
                    if lexemes[xx][0] == "IM OUTTA YR":
                        for_struct["last_pointer"] = xx
                        break

            elif current_function:
                ender = functions[current_function]["ender"][0]

                if ender == "Conditional Confirmation":
                    pass

                elif ender == "Function Return Statement":
                    continue

                elif ender == "Break Identifier":
                    pass

                functions[current_function]["ret_value"] = None
                x = functions[current_function]["ret_pointer"] + 1

                for v in functions[current_function]["params"]:
                    del variables[v]

                current_function = None

                continue

            elif current_lexeme_class == "Function Call":
                fn_name = lexemes[x][1].lower()
                if fn_name not in functions:
                    result.append(f"SYNTAX ERROR: Called '{fn_name}' but was not declared")
                    error = True

                fn = functions[fn_name]

                arguments = lexemes[x][2:]
                l1 = len(arguments)
                l2 = len(fn["params"])
                if len(arguments) != len(fn["params"]):
                    result.append(f"SYNTAX ERROR: Expected {l2} arguments but got {l1}")
                    error = True

                if error:
                    x = fn["last_pointer"] + 1
                    continue

                for i in range(len(arguments)):
                    variables[fn["params"][i]] = variables[arguments[i]]

                current_function = fn_name
                fn["ret_pointer"] = x
                x = fn["start_pointer"] + 1
                continue

            elif current_lexeme_class == "Function Declaration":
                fn_name = lexemes[x][1].lower()
                fn_params = lexemes[x][2:]

                func = {
                    "name": fn_name,
                    "start_pointer": x,
                    "params": fn_params,
                    "ret_value": None,
                }
                for xx in range(x, len(lexemes)):
                    if lexemeClass[xx][0] in [
                        "Conditional Confirmation",
                        "Function Return Statement",
                        "Break Identifier",
                    ]:
                        # func["last_pointer"] = x + xx
                        func["last_pointer"] = xx + 1
                        func["ender"] = list(lexemes[xx])

                        ii = 0
                        while lexemeClass[xx][ii] in [
                            "Conditional Confirmation",
                            "Function Return Statement",
                        ]:
                            lexemes[xx].pop(0)
                            ii += 1

                        break

                functions[fn_name] = func
                x = func["last_pointer"]
                continue

        # skip is True
        else:
            x += 1
            continue

        x += 1

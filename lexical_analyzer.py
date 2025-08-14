# Barrientos, John Paul
# Santos, Pamela Joy
# Vargas, Patricia Mae

import re

# Regular expressions for lexemes
regex_patterns = {
    # Code Delimiters
    "^HAI":"Program Starting Delimiter",
    "^KTHXBYE":"Program Ending Delimiter",

    # I/O
    "^GIMMEH":"Input Identifier",
    "^VISIBLE":"Print Operation",

    # Variable Declaration and Assignment
    "^WAZZUP":"Declaration Starting Delimiter",
    "^BUHBYE":"Declaration Ending Delimiter",
    "^I\sHAS\sA":"Variable Declaration",
    "^ITZ":"Variable Assignment",
    "^R":"Assignment Operator",
    "^IT[ ]|^IT":"Temporary Variable",

    # Arithmetic Operations
    "^SUM\sOF":"Addition Operation",
    "^DIFF\sOF":"Subtraction Operation",
    "^PRODUKT\sOF":"Multiplication Operation",
    "^QUOSHUNT\sOF":"Division Operation",
    "^MOD\sOF":"Modulo Operation",
    "^BIGGR\sOF":"Max Operation",
    "^SMALLR\sOF":"Min Operation",

    # Boolean Operations
    "^BOTH\sOF":"AND Operation",
    "^EITHER\sOF":"OR Operation",
    "^WON\sOF":"XOR Operation",
    "^NOT":"NOT Operation",
    "^BOTH\sSAEM":"Equal Operation",
    "^DIFFRINT":"Not Equal Operation",

    # Boolean Arity Operations
    "^ALL\sOF":"Infinite Arity AND Operation",
    "^ANY\sOF":"Infinite Arity OR Operation",
    "^SMOOSH":"Infinite Arity Concatenation",
    "^MKAY":"Infinite Arity Terminator",

    # Connector
    "^AN":"Operation Connector",
    "^\+":"Print Connector",

    # Conditional Statements
    "^O\sRLY\?":"If-Then Starting Statement",
    "^YA\sRLY":"If Clause",
    "^MEBBE":"Else If Clause",
    "^NO\sWAI":"Else Clause",
    "^OMGWTF":"Switch Case Default Condition",
    "^WTF\?":"Switch Case Statement",
    "^OMG":"Switch Case Conditions",
    "^GTFO":"Break Identifier",
    "^OIC":"If-Then Ending Statement",

    # Data Types
    "^-?[0-9]{1,}\.[0-9][ ]|^-?[0-9]{1,}\.[0-9]*":"NUMBAR Literal",
    "^-?[0-9]{1,}[ ]|^-?[0-9]{1,}":"NUMBR Literal",
    "^\"[^\"]*\"":"YARN Literal",
    "^WIN|^FAIL":"TROOF Literal",

    # Loop Statement
    "^IM\sIN\sYR":"Loop Starting Statement",
    "^UPPIN\sYR": "Increment",
    "^NERFIN\sYR": "Decrement",
    "^TIL":"Loop Condition Delimiter 1",
    "^WILE":"Loop Condition Delimiter 2",
    "^IM\sOUTTA\sYR":"Loop Ending Statement",

    # Function
    "^GTFO": "Break Identifier",
    "^NOOB": "Null Literal",
    "^HOW\sIZ\sI": "Function Declaration",
    "^FOUND\sYR": "Function Return Statement",
    "^IF\sU\sSAY\sSO": "Conditional Confirmation",
    "^IT": "Implicit Variable",
    "^I\sIZ": "Function Call",

    # Typecasting
    "^IS\sNOW\sA":"Type Cast Keyword 1",
    "^MAEK":"Type Cast Keyword 2",
    "^A":"A Delimiter",

    # Other Characters
    "^!":"New Line Suppressor",

    # Identifier
    "^[a-z,A-Z][a-z,A-Z,0-9,_]*":"Identifier"
}


lexemes_per_line = []
lexeme_class_per_line = []
lexemes = []
lexeme_class = []
variables = {}

def find_lexemes(reg, item, line_number):
    global variables, lexemes_per_line, lexeme_class_per_line
    lex1 = re.search(reg, item)
    if reg == "^\"[^\"]*\"":
        if lex1 is not None:
            lexemes_per_line.append('"')
            lexeme_class_per_line.append("String Delimiter")
            item = item.replace(lex1.group(), '', 1)
            lexemes_per_line.append(lex1.group().replace('"', ''))
            lexeme_class_per_line.append(regex_patterns[reg])
            lexemes_per_line.append('"')
            lexeme_class_per_line.append("String Delimiter")
            return [True, item, line_number]
    else:
        if lex1 is not None:
            item = item.replace(lex1.group(), '', 1)
            lexemes_per_line.append(lex1.group())
            lexeme_class_per_line.append(regex_patterns[reg])
            return [True, item, line_number]
    return [False, item, line_number]

def lexer(message, line_number):
    trigger = 0
    message = message.strip()
    if message != '':
        for x in regex_patterns.keys():
            result = find_lexemes(x, message, line_number)
            if result[0] == True:
                trigger = 1
                break
        if trigger == 1:
            lexer(result[1], result[2])
        else:
            print("Detected an unidentified lexeme in line " + str(line_number))
            exit()

def main_lexer(content):
    global lexemes, lexeme_class, variables, lexemes_per_line, lexeme_class_per_line
    lexemes = []
    lexeme_class = []
    variables = {}
    comment = 0
    line_number = 0

    for x in range(len(content)):
        lexemes_per_line = []
        lexeme_class_per_line = []
        line_number = x + 1
        content[x] = content[x].strip()

        lex1 = re.search("^BTW", content[x])
        if lex1 is not None:
            continue
        lex1 = re.search("^OBTW", content[x])
        if lex1 is not None:
            comment = 1
            continue
        lex1 = re.search("^TLDR", content[x])
        if lex1 is not None:
            comment = 0
            continue
        if comment == 0:
            lexer(content[x], line_number)

        if x != '':
            if lexemes_per_line != []:
                lexemes.append(lexemes_per_line)
                lexeme_class.append(lexeme_class_per_line)

# Read input LOLCODE file
input_file_path = 'source code/sample.lol'      # Sample LOLCODE file
with open(input_file_path, 'r') as input_file:
    content = input_file.readlines()

# Process LOLCODE content
main_lexer(content)

# Write lexemes to output file
# output_file_path = 'output_lexemes.txt'
# with open(output_file_path, 'w') as output_file:
#     for line_lexemes, line_classes in zip(lexemes, lexeme_class):
#         output_file.write(', '.join(line_lexemes) + '\n')
#         output_file.write(', '.join(line_classes) + '\n\n')


# for line_lexemes, line_classes in zip(lexemes, lexeme_class):
#     print(', '.join(line_lexemes) + '\n')
#     print(', '.join(line_classes) + '\n\n')

# print(f'Lexemes written to {output_file_path}')

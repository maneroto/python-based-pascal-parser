from Token import Token
from SymbolTables import SymbolTables
from FirstSet import FirstSet
from FollowSet import FollowSet
from Tag import Tag

'''
La tabla deberia de contener la clasificacion
'''

class Parser:
    __globalScope: str = "global"
    __tokens: list[Token]
    __scope: str
    __response: SymbolTables

    def __init__(self, symbolTables: SymbolTables):
        self.__scope = self.__globalScope
        self.__tokens = symbolTables.getTokens().copy()
        self.__response = symbolTables

    # Start the parsing process
    def parse(self):
        self.__start()
    
    # Raise an error with a message and the token that caused it
    def __raiseError(self, message: str, token: Token):
        raise Exception(f"Syntax error: {message}, found {token.__str__()}")
    
    # Check if the current token is the expected one
    def __isTag(self, tag: Tag):
        if len(self.__tokens) == 0:
            raise Exception(f"Syntax error: expected {tag.name}, found nothing")
        
        if self.__tokens[0].getTag() == tag:
            return True

        return False
    
    # Match the current token with the expected one
    def __match(self, tag: Tag):
        if len(self.__tokens) == 0:
            raise Exception(f"Syntax error: expected {tag.name}, found nothing")
        
        if self.__tokens[0].getTag() == tag:
            self.__tokens.pop(0)

        else:
            raise Exception(f"Syntax error: expected {tag.name}, found {self.__tokens[0].getTag().name} at line {self.__tokens[0].getLine()}")
        
    def __start(self):
        if FirstSet.hasTag(FirstSet.FIRST_START.value, self.__tokens[0].getTag()):
            self.__match(Tag.KEYWORD_PROGRAM)
            self.__match(Tag.TYPE_IDENTIFIER)
            self.__match(Tag.SYMBOL_SEMICOLON)
            self.__declarationBlock()
            self.__mainBlock()

        elif FirstSet.requiresFollow(FirstSet.FIRST_START.value) and FollowSet.hasTag(FollowSet.FOLLOW_START.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid start of program", self.__tokens[0])
    
    def __declarationBlock(self):
        if FirstSet.hasTag(FirstSet.FIRST_DECLARATION_BLOCK.value, self.__tokens[0].getTag()):
            self.__varsBlock()
            self.__functionsBlock()
            self.__proceduresBlock()

        elif FirstSet.requiresFollow(FirstSet.FIRST_DECLARATION_BLOCK.value) and FollowSet.hasTag(FollowSet.FOLLOW_DECLARATION_BLOCK.value, self.__tokens[0].getTag()):
            return 
        
        else:
            self.__raiseError("Invalid declaration block", self.__tokens[0])

    def __mainBlock(self):
        if FirstSet.hasTag(FirstSet.FIRST_MAIN_BLOCK.value, self.__tokens[0].getTag()):
            self.__compoundStatement()
            self.__match(Tag.SYMBOL_DOT)

        elif FirstSet.requiresFollow(FirstSet.FIRST_MAIN_BLOCK.value) and FollowSet.hasTag(FollowSet.FOLLOW_MAIN_BLOCK.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid main block", self.__tokens[0])

    def __varsBlock(self):
        if FirstSet.hasTag(FirstSet.FIRST_VARS_BLOCK.value, self.__tokens[0].getTag()):
            self.__match(Tag.KEYWORD_VAR)
            self.__varDeclaration()

        elif FirstSet.requiresFollow(FirstSet.FIRST_VARS_BLOCK.value) and FollowSet.hasTag(FollowSet.FOLLOW_VARS_BLOCK.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid vars block", self.__tokens[0])

    def __varDeclaration(self):
        if FirstSet.hasTag(FirstSet.FIRST_VAR_DECLARATION.value, self.__tokens[0].getTag()):
            self.__varList()
            self.__match(Tag.SYMBOL_COLON)
            self.__typeSpecifier()
            self.__match(Tag.SYMBOL_SEMICOLON)
            self.__extendedVarDeclaration()

        elif FirstSet.requiresFollow(FirstSet.FIRST_VAR_DECLARATION.value) and FollowSet.hasTag(FollowSet.FOLLOW_VAR_DECLARATION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid var declaration", self.__tokens[0])
    
    def __extendedVarDeclaration(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_VAR_DECLARATION.value, self.__tokens[0].getTag()):
            self.__varList()
            self.__match(Tag.SYMBOL_COLON)
            self.__typeSpecifier()
            self.__match(Tag.SYMBOL_SEMICOLON)
            self.__extendedVarDeclaration()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_VAR_DECLARATION.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_VAR_DECLARATION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended var declaration", self.__tokens[0])

    def __varList(self):
        if FirstSet.hasTag(FirstSet.FIRST_VAR_LIST.value, self.__tokens[0].getTag()):

            if self.__isTag(Tag.TYPE_IDENTIFIER):
                scopedToken = self.__tokens[0]
                scopedToken.setScope(self.__scope)
                self.__response.getIdentifiers().update([scopedToken])

            self.__match(Tag.TYPE_IDENTIFIER)
            self.__extendedVarList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_VAR_LIST.value) and FollowSet.hasTag(FollowSet.FOLLOW_VAR_LIST.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid var list", self.__tokens[0])

    def __extendedVarList(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_VAR_LIST.value, self.__tokens[0].getTag()):
            self.__match(Tag.SYMBOL_COMMA)
            self.__match(Tag.TYPE_IDENTIFIER)
            self.__extendedVarList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_VAR_LIST.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_VAR_LIST.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended var list", self.__tokens[0])

    def __typeSpecifier(self):
        if FirstSet.hasTag(FirstSet.FIRST_TYPE_SPECIFIER.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.KEYWORD_INTEGER:
                self.__match(Tag.KEYWORD_INTEGER)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_REAL:
                self.__match(Tag.KEYWORD_REAL)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_STRING:
                self.__match(Tag.KEYWORD_STRING)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_ARRAY:
                self.__match(Tag.KEYWORD_ARRAY)
                self.__match(Tag.SYMBOL_OPEN_SQUARE_BRACKET)
                self.__match(Tag.TYPE_INTEGER)
                self.__match(Tag.SYMBOL_DOT)
                self.__match(Tag.SYMBOL_DOT)
                self.__match(Tag.TYPE_INTEGER)
                self.__match(Tag.SYMBOL_CLOSE_SQUARE_BRACKET)
                self.__match(Tag.KEYWORD_OF)
                self.__basicType()

        elif FirstSet.requiresFollow(FirstSet.FIRST_TYPE_SPECIFIER.value) and FollowSet.hasTag(FollowSet.FOLLOW_TYPE_SPECIFIER.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid type specifier", self.__tokens[0])

    def __basicType(self):
        if FirstSet.hasTag(FirstSet.FIRST_BASIC_TYPE.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.KEYWORD_INTEGER:
                self.__match(Tag.KEYWORD_INTEGER)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_REAL:
                self.__match(Tag.KEYWORD_REAL)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_STRING:
                self.__match(Tag.KEYWORD_STRING)

        elif FirstSet.requiresFollow(FirstSet.FIRST_BASIC_TYPE.value) and FollowSet.hasTag(FollowSet.FOLLOW_BASIC_TYPE.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid basic type", self.__tokens[0])

    def __functionsBlock(self):
        if FirstSet.hasTag(FirstSet.FIRST_FUNCTIONS_BLOCK.value, self.__tokens[0].getTag()):
            self.__functionDeclaration()
            self.__functionsBlock()

        elif FirstSet.requiresFollow(FirstSet.FIRST_FUNCTIONS_BLOCK.value) and FollowSet.hasTag(FollowSet.FOLLOW_FUNCTIONS_BLOCK.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid functions block", self.__tokens[0])

    def __functionDeclaration(self):
        if FirstSet.hasTag(FirstSet.FIRST_FUNCTION_DECLARATION.value, self.__tokens[0].getTag()):
            newScope = self.__scope

            self.__match(Tag.KEYWORD_FUNCTION)

            if self.__isTag(Tag.TYPE_IDENTIFIER):
                newScope = str(self.__tokens[0].getValue())

            self.__match(Tag.TYPE_IDENTIFIER)

            self.__scope = newScope

            self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
            self.__params()
            self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)
            self.__match(Tag.SYMBOL_COLON)
            self.__typeSpecifier()
            self.__match(Tag.SYMBOL_SEMICOLON)
            self.__varsBlock()
            self.__compoundStatement()
            self.__match(Tag.SYMBOL_SEMICOLON)

            self.__scope = self.__globalScope

        elif FirstSet.requiresFollow(FirstSet.FIRST_FUNCTION_DECLARATION.value) and FollowSet.hasTag(FollowSet.FOLLOW_FUNCTION_DECLARATION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid function declaration", self.__tokens[0])

    def __proceduresBlock(self):
        if FirstSet.hasTag(FirstSet.FIRST_PROCEDURES_BLOCK.value, self.__tokens[0].getTag()):
            self.__procedureDeclaration()
            self.__proceduresBlock()

        elif FirstSet.requiresFollow(FirstSet.FIRST_PROCEDURES_BLOCK.value) and FollowSet.hasTag(FollowSet.FOLLOW_PROCEDURES_BLOCK.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid procedures block", self.__tokens[0])

    def __procedureDeclaration(self):
        if FirstSet.hasTag(FirstSet.FIRST_PROCEDURE_DECLARATION.value, self.__tokens[0].getTag()):
            newScope = self.__scope

            self.__match(Tag.KEYWORD_PROCEDURE)

            if self.__isTag(Tag.TYPE_IDENTIFIER):
                newScope = str(self.__tokens[0].getValue())

            self.__match(Tag.TYPE_IDENTIFIER)

            self.__scope = newScope

            self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
            self.__params()
            self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)
            self.__match(Tag.SYMBOL_SEMICOLON)
            self.__varsBlock()
            self.__compoundStatement()
            self.__match(Tag.SYMBOL_SEMICOLON)

            self.__scope = self.__globalScope

        elif FirstSet.requiresFollow(FirstSet.FIRST_PROCEDURE_DECLARATION.value) and FollowSet.hasTag(FollowSet.FOLLOW_PROCEDURE_DECLARATION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid procedure declaration", self.__tokens[0])

    def __params(self):
        if FirstSet.hasTag(FirstSet.FIRST_PARAMS.value, self.__tokens[0].getTag()):
            if FirstSet.hasTag(FirstSet.FIRST_VAR_LIST.value, self.__tokens[0].getTag()):
                self.__varList()
                self.__match(Tag.SYMBOL_COLON)
                self.__typeSpecifier()
                self.__match(Tag.SYMBOL_SEMICOLON)
                self.__params()

        elif FirstSet.requiresFollow(FirstSet.FIRST_PARAMS.value) and FollowSet.hasTag(FollowSet.FOLLOW_PARAMS.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid params", self.__tokens[0])

    def __compoundStatement(self):
        if FirstSet.hasTag(FirstSet.FIRST_COMPOUND_STATEMENT.value, self.__tokens[0].getTag()):
            self.__match(Tag.KEYWORD_BEGIN)
            self.__statementList()
            self.__match(Tag.KEYWORD_END)

        elif FirstSet.requiresFollow(FirstSet.FIRST_COMPOUND_STATEMENT.value) and FollowSet.hasTag(FollowSet.FOLLOW_COMPOUND_STATEMENT.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid compound statement", self.__tokens[0])

    def __statementList(self):
        if FirstSet.hasTag(FirstSet.FIRST_STATEMENT_LIST.value, self.__tokens[0].getTag()):
            self.__statement()
            self.__match(Tag.SYMBOL_SEMICOLON)
            self.__extendedStatementList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_STATEMENT_LIST.value) and FollowSet.hasTag(FollowSet.FOLLOW_STATEMENT_LIST.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid statement list", self.__tokens[0])

    def __extendedStatementList(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_STATEMENT_LIST.value, self.__tokens[0].getTag()):
            self.__statement()
            self.__match(Tag.SYMBOL_SEMICOLON)
            self.__extendedStatementList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_STATEMENT_LIST.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_STATEMENT_LIST.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended statement list", self.__tokens[0])

    def __statement(self):
        if FirstSet.hasTag(FirstSet.FIRST_STATEMENT.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.TYPE_IDENTIFIER:
                self.__match(Tag.TYPE_IDENTIFIER)
                self.__extendedStatement()
            elif self.__tokens[0].getTag() == Tag.KEYWORD_BEGIN:
                self.__match(Tag.KEYWORD_BEGIN)
                self.__statementList()
                self.__match(Tag.KEYWORD_END)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_IF:
                self.__match(Tag.KEYWORD_IF)
                self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
                self.__logicExpression()
                self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)
                self.__match(Tag.KEYWORD_THEN)
                self.__statement()
                self.__extendedSelectionStatement()
            elif self.__tokens[0].getTag() == Tag.KEYWORD_FOR:
                self.__match(Tag.KEYWORD_FOR)
                self.__match(Tag.TYPE_IDENTIFIER)
                self.__match(Tag.OPERATOR_ASSIGN)
                self.__match(Tag.TYPE_INTEGER)
                self.__match(Tag.KEYWORD_TO)
                self.__match(Tag.TYPE_INTEGER)
                self.__match(Tag.KEYWORD_DO)
                self.__statement()
            elif self.__tokens[0].getTag() == Tag.KEYWORD_REPEAT:
                self.__match(Tag.KEYWORD_REPEAT)
                self.__statementList()
                self.__match(Tag.KEYWORD_UNTIL)
                self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
                self.__logicExpression()
                self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_READLN:
                self.__match(Tag.KEYWORD_READLN)
                self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
                self.__varList()
                self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)
            elif self.__tokens[0].getTag() == Tag.KEYWORD_WRITELN:
                self.__match(Tag.KEYWORD_WRITELN)
                self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
                self.__outputList()
                self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)

        elif FirstSet.requiresFollow(FirstSet.FIRST_STATEMENT.value) and FollowSet.hasTag(FollowSet.FOLLOW_STATEMENT.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid statement", self.__tokens[0])

    def __extendedStatement(self):
        if self.__tokens[0].getTag() == Tag.SYMBOL_OPEN_PARENTHESIS:
            self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
            self.__args()
            self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_STATEMENT.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_STATEMENT.value, self.__tokens[0].getTag()):
            return

        else:
            self.__extendedVar()
            self.__match(Tag.OPERATOR_ASSIGN)
            self.__extendedAssignmentStatement()

    def __extendedAssignmentStatement(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_ASSIGNMENT_STATEMENT.value, self.__tokens[0].getTag()):
            if FirstSet.hasTag(FirstSet.FIRST_BASIC_EXPRESSION.value, self.__tokens[0].getTag()):
                self.__basicExpression()
                self.__extendedArithmeticExpression()
            elif self.__tokens[0].getTag() == Tag.TYPE_STRING:
                self.__match(Tag.TYPE_STRING)
            else:
                self.__raiseError("Invalid extended assignment statement", self.__tokens[0])

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_ASSIGNMENT_STATEMENT.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_ASSIGNMENT_STATEMENT.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended assignment statement", self.__tokens[0])

    def __extendedSelectionStatement(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_SELECTION_STATEMENT.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.KEYWORD_ELSE:
                self.__match(Tag.KEYWORD_ELSE)
                self.__statement()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_SELECTION_STATEMENT.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_SELECTION_STATEMENT.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended selection statement", self.__tokens[0])

    def __outputList(self):
        if FirstSet.hasTag(FirstSet.FIRST_OUTPUT_LIST.value, self.__tokens[0].getTag()):
            self.__output()
            self.__extendedOutputList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_OUTPUT_LIST.value) and FollowSet.hasTag(FollowSet.FOLLOW_OUTPUT_LIST.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid output list", self.__tokens[0])

    def __extendedOutputList(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_OUTPUT_LIST.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.SYMBOL_COMMA:
                self.__match(Tag.SYMBOL_COMMA)
                self.__output()
                self.__outputList()
                self.__extendedOutputList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_OUTPUT_LIST.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_OUTPUT_LIST.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended output list", self.__tokens[0])

    def __output(self):
        if FirstSet.hasTag(FirstSet.FIRST_OUTPUT.value, self.__tokens[0].getTag()):
            if FirstSet.hasTag(FirstSet.FIRST_BASIC_EXPRESSION.value, self.__tokens[0].getTag()):
                self.__basicExpression()
                self.__extendedArithmeticExpression()
            elif self.__tokens[0].getTag() == Tag.TYPE_STRING:
                self.__match(Tag.TYPE_STRING)

        elif FirstSet.requiresFollow(FirstSet.FIRST_OUTPUT.value) and FollowSet.hasTag(FollowSet.FOLLOW_OUTPUT.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid output", self.__tokens[0])

    def __logicExpression(self):
        if FirstSet.hasTag(FirstSet.FIRST_LOGIC_EXPRESSION.value, self.__tokens[0].getTag()):
            self.__arithmeticExpression()
            self.__relop()
            self.__arithmeticExpression()

        elif FirstSet.requiresFollow(FirstSet.FIRST_LOGIC_EXPRESSION.value) and FollowSet.hasTag(FollowSet.FOLLO_LOGIC_EXPRESSION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid logic expression", self.__tokens[0])

    def __relop(self):
        if FirstSet.hasTag(FirstSet.FIRST_RELOP.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.OPERATOR_LE:
                self.__match(Tag.OPERATOR_LE)
            elif self.__tokens[0].getTag() == Tag.OPERATOR_LT:
                self.__match(Tag.OPERATOR_LT)
            elif self.__tokens[0].getTag() == Tag.OPERATOR_GT:
                self.__match(Tag.OPERATOR_GT)
            elif self.__tokens[0].getTag() == Tag.OPERATOR_GE:
                self.__match(Tag.OPERATOR_GE)
            elif self.__tokens[0].getTag() == Tag.OPERATOR_EQ:
                self.__match(Tag.OPERATOR_EQ)
            elif self.__tokens[0].getTag() == Tag.OPERATOR_NE:
                self.__match(Tag.OPERATOR_NE)

        elif FirstSet.requiresFollow(FirstSet.FIRST_RELOP.value) and FollowSet.hasTag(FollowSet.FOLLOW_RELOP.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid relop", self.__tokens[0])

    def __arithmeticExpression(self):
        if FirstSet.hasTag(FirstSet.FIRST_ARITHMETIC_EXPRESSION.value, self.__tokens[0].getTag()):
            self.__basicExpression()
            self.__extendedArithmeticExpression()

        elif FirstSet.requiresFollow(FirstSet.FIRST_ARITHMETIC_EXPRESSION.value) and FollowSet.hasTag(FollowSet.FOLLOW_ARITHMETIC_EXPRESSION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid arithmetic expression", self.__tokens[0])

    def __extendedArithmeticExpression(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_ARITHMETIC_EXPRESSION.value, self.__tokens[0].getTag()):
            if FirstSet.hasTag(FirstSet.FIRST_PRIMARY_OPERATOR.value, self.__tokens[0].getTag()):
                self.__primaryOperator()
                self.__arithmeticExpression()
                self.__extendedArithmeticExpression()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_ARITHMETIC_EXPRESSION.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_ARITHMETIC_EXPRESSION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended arithmetic expression", self.__tokens[0])

    def __basicExpression(self):
        if FirstSet.hasTag(FirstSet.FIRST_BASIC_EXPRESSION.value, self.__tokens[0].getTag()):
            self.__factor()
            self.__extendedBasicExpression()

        elif FirstSet.requiresFollow(FirstSet.FIRST_BASIC_EXPRESSION.value) and FollowSet.hasTag(FollowSet.FOLLOW_BASIC_EXPRESSION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid basic expression", self.__tokens[0])

    def __extendedBasicExpression(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_BASIC_EXPRESSION.value, self.__tokens[0].getTag()):
            if FirstSet.hasTag(FirstSet.FIRST_BASIC_OPERATOR.value, self.__tokens[0].getTag()):
                self.__basicOperator()
                self.__basicExpression()
                self.__extendedBasicExpression()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_BASIC_EXPRESSION.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_BASIC_EXPRESSION.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended basic expression", self.__tokens[0])

    def __primaryOperator(self):
        if FirstSet.hasTag(FirstSet.FIRST_PRIMARY_OPERATOR.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.OPERATOR_PLUS:
                self.__match(Tag.OPERATOR_PLUS)
            elif self.__tokens[0].getTag() == Tag.OPERATOR_MINUS:
                self.__match(Tag.OPERATOR_MINUS)

        elif FirstSet.requiresFollow(FirstSet.FIRST_PRIMARY_OPERATOR.value) and FollowSet.hasTag(FollowSet.FOLLOW_PRIMARY_OPERATOR.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid primary operator", self.__tokens[0])

    def __basicOperator(self):
        if FirstSet.hasTag(FirstSet.FIRST_BASIC_OPERATOR.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.OPERATOR_MULTIPLY:
                self.__match(Tag.OPERATOR_MULTIPLY)
            elif self.__tokens[0].getTag() == Tag.OPERATOR_DIVIDE:
                self.__match(Tag.OPERATOR_DIVIDE)

        elif FirstSet.requiresFollow(FirstSet.FIRST_BASIC_OPERATOR.value) and FollowSet.hasTag(FollowSet.FOLLOW_BASIC_OPERATOR.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid basic operator", self.__tokens[0])

    def __factor(self):
        if FirstSet.hasTag(FirstSet.FIRST_FACTOR.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.SYMBOL_OPEN_PARENTHESIS:
                self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
                self.__arithmeticExpression()
                self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)
            elif self.__tokens[0].getTag() == Tag.TYPE_IDENTIFIER:
                self.__match(Tag.TYPE_IDENTIFIER)
                self.__extendedFactor()
            elif self.__tokens[0].getTag() == Tag.TYPE_INTEGER:
                self.__match(Tag.TYPE_INTEGER)
            elif self.__tokens[0].getTag() == Tag.TYPE_REAL:
                self.__match(Tag.TYPE_REAL)

        elif FirstSet.requiresFollow(FirstSet.FIRST_FACTOR.value) and FollowSet.hasTag(FollowSet.FOLLOW_FACTOR.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid factor", self.__tokens[0])

    def __extendedFactor(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_FACTOR.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.SYMBOL_OPEN_SQUARE_BRACKET:
                self.__match(Tag.SYMBOL_OPEN_SQUARE_BRACKET)
                self.__arithmeticExpression()
                self.__match(Tag.SYMBOL_CLOSE_SQUARE_BRACKET)
            elif self.__tokens[0].getTag() == Tag.SYMBOL_OPEN_PARENTHESIS:
                self.__match(Tag.SYMBOL_OPEN_PARENTHESIS)
                self.__args()
                self.__match(Tag.SYMBOL_CLOSE_PARENTHESIS)

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_FACTOR.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_FACTOR.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended factor", self.__tokens[0])
    
    def __extendedVar(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_VAR.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.SYMBOL_OPEN_SQUARE_BRACKET:
                self.__match(Tag.SYMBOL_OPEN_SQUARE_BRACKET)
                self.__arithmeticExpression()
                self.__match(Tag.SYMBOL_CLOSE_SQUARE_BRACKET)

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_VAR.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_VAR.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended var", self.__tokens[0])

    def __args(self):
        if FirstSet.hasTag(FirstSet.FIRST_ARGS.value, self.__tokens[0].getTag()):
            if FirstSet.hasTag(FirstSet.FIRST_ARITHMETIC_EXPRESSION.value, self.__tokens[0].getTag()):
                self.__arithmeticExpression()
                self.__extendedArgList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_ARGS.value) and FollowSet.hasTag(FollowSet.FOLLOW_ARGS.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid args", self.__tokens[0])

    def __extendedArgList(self):
        if FirstSet.hasTag(FirstSet.FIRST_EXTENDED_ARG_LIST.value, self.__tokens[0].getTag()):
            if self.__tokens[0].getTag() == Tag.SYMBOL_COMMA:
                self.__match(Tag.SYMBOL_COMMA)
                self.__arithmeticExpression()
                self.__extendedArgList()

        elif FirstSet.requiresFollow(FirstSet.FIRST_EXTENDED_ARG_LIST.value) and FollowSet.hasTag(FollowSet.FOLLOW_EXTENDED_ARG_LIST.value, self.__tokens[0].getTag()):
            return
        
        else:
            self.__raiseError("Invalid extended arg list", self.__tokens[0])

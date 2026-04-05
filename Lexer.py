from enum import Enum
from typing import Optional, TextIO, cast

from Lexemes import Symbol, Whitespace, Keyword
from TerminalState import AcceptantState, ErrorState
from TransitionsTable import TransitionsTable
from Tag import Tag
from Token import Token
from SymbolTables import SymbolTables

# region Lexer        
class Lexer:
    __debug: bool # Activate or deactivate helpful printing
    __file: TextIO  # Source file
    __line: int # Current line beign read
    __currentChar: str # Current input char
    __currentValue: str # To store the current read value (sequence of characters)
    __transitionsTable: TransitionsTable # It stores the generated transitions table
    __acceptantStates: dict[str, Tag] # To map the acceptant states to token indexes
    __errorStates: dict # To map the error states to error messages
    __response: SymbolTables # The returning object from the scanning process

    def __init__(self, filepath: str, symbolTables: SymbolTables, debug: bool = False):
        self.__file = open(filepath, "r")
        self.__debug = debug
        self.__line = 1
        self.__currentChar = ''
        self.__currentValue = ''
        self.__response = symbolTables
        self.__transitionsTable = TransitionsTable()
        # Map acceptant states to correspnding tags
        self.__acceptantStates = {
                AcceptantState.WHITESPACE: Tag.WHITESPACE,
                AcceptantState.INTEGER: Tag.TYPE_INTEGER,
                AcceptantState.REAL: Tag.TYPE_REAL,
                AcceptantState.RANGE: Tag.TYPE_RANGE,
                AcceptantState.IDENTIFIER: Tag.TYPE_IDENTIFIER,
                AcceptantState.STRING: Tag.TYPE_STRING,
                AcceptantState.SINGLE_LINE_COMMENT: Tag.COMMENT_SINGLE_LINE,
                AcceptantState.OPEN_PARENTHESIS: Tag.SYMBOL_OPEN_PARENTHESIS,
                AcceptantState.MULTIPLE_LINES_COMMENT: Tag.COMMENT_MULTIPLE_LINES,
                AcceptantState.LESSER_THAN: Tag.OPERATOR_LT,
                AcceptantState.NOT_EQUAL: Tag.OPERATOR_NE,
                AcceptantState.LESSER_EQUAL: Tag.OPERATOR_LE,
                AcceptantState.GREATER_THAN: Tag.OPERATOR_GT,
                AcceptantState.GREATER_EQUAL: Tag.OPERATOR_GE,
                AcceptantState.COLON: Tag.SYMBOL_COLON,
                AcceptantState.ASSIGNMENT: Tag.OPERATOR_ASSIGN,
                AcceptantState.DOT: Tag.SYMBOL_DOT,
                AcceptantState.COMA: Tag.SYMBOL_COMMA,
                AcceptantState.SEMICOLON: Tag.SYMBOL_SEMICOLON,
                AcceptantState.PLUS: Tag.OPERATOR_PLUS,
                AcceptantState.MINUS: Tag.OPERATOR_MINUS,
                AcceptantState.SLASH: Tag.OPERATOR_DIVIDE,
                AcceptantState.ASTERISK: Tag.OPERATOR_MULTIPLY,
                AcceptantState.OPEN_SQUARE_BRACKET: Tag.SYMBOL_OPEN_SQUARE_BRACKET,
                AcceptantState.CLOSE_SQUARE_BRACKET: Tag.SYMBOL_CLOSE_SQUARE_BRACKET,
                AcceptantState.EQUAL: Tag.OPERATOR_EQ,
                AcceptantState.CLOSE_BRACKET: Tag.SYMBOL_CLOSE_BRACKET,
                AcceptantState.CLOSE_PARENTHESIS: Tag.SYMBOL_CLOSE_PARENTHESIS,
        }
        # Map error states to corresponding error messages
        self.__errorStates = {
            ErrorState.UNKNOWN_CHARACTER: 'Unknown character',
            ErrorState.WRONG_REAL_FORMAT: 'Wrong real format',
            ErrorState.WRONG_IDENTIFIER_FORMAT: 'Wrong identifier format',
            ErrorState.UNCLOSED_STRING: 'Unclosed string',
            ErrorState.UNCLOSED_SINGLE_LINE_COMMENT: 'Unclosed single line comment',
        }

    # Public getter to retrieve the transition table
    def getTable(self):
        return self.__transitionsTable.getTable()

    # Public getter to obtain the current reading line
    def getLine(self) -> int:
        return self.__line
    
    # Retrieve the transition with the given state and the current value
    def getTransition(self, state) -> Optional[Enum | int]:
          return self.__transitionsTable.getTransition(state, self.__currentChar)
    
    # Read next character from file
    def read(self) -> None:
        self.__currentChar = self.__file.read(1)
        if self.__currentChar == '\n':
            self.__line += 1

    # Check if the given char is a delimiter
    def isDelimiter(self, char: str) -> bool:
        return char in [*iter(Symbol), *iter(Whitespace)]
    
    # Check if the current input char is delimiter
    def isCurrentDelimiter(self) -> bool:
        return self.isDelimiter(self.__currentChar)

    # Check if the given state is terminal
    def isTerminalState(self, state: int | Enum) -> bool:
        return isinstance(state, str) and (self.__acceptantStates.get(state) is not None or self.__errorStates.get(state) is not None)
    
    # Print an error message according to the received error	
    def handleError(self, errorState: str) -> None:
        errorMessage = self.__errorStates.get(errorState)
        raise Exception(f'Lexical Exception [{errorState}]: {errorMessage}. Line ({self.__line})')
    
    # Function to handle when a given tag is a range, so it splits into integer and dots
    def __handleRange(self, range: str) -> None:
        dots: list = []
        integer: str = ""
        # Read the integer part, add dots to an array
        for char in range:
            if char.isdigit():
                integer += char
            else:
                dots.append(char)

        # We need to register integer first, then dots
        self.__response.register(Token(Tag.TYPE_INTEGER, integer, self.__line))
        for dot in dots:
            self.__response.register(Token(Tag.SYMBOL_DOT, dot, self.__line))

    # Function to handle when we reached an acceptant state
    def acceptState(self, acceptedTag: Tag) -> None:

        # If the current character is a delimiter and the acceptant state is from state 0, we need move forward
        if (self.isCurrentDelimiter() and self.__acceptantStates.get(cast(str, self.getTransition(0))) == acceptedTag):
            self.__currentValue = self.__currentChar
            self.read()
        
        # If the accepted tag is one of the contained in the list, that means that we recognized the closing char, we need to move forward
        elif acceptedTag in [Tag.COMMENT_MULTIPLE_LINES, Tag.COMMENT_SINGLE_LINE, Tag.TYPE_STRING, Tag.OPERATOR_ASSIGN, Tag.OPERATOR_GE, Tag.OPERATOR_LE, Tag.OPERATOR_NE]:
            self.__currentValue += self.__currentChar
            self.read()
        
        # Send value to uppercase to recongnize keywords
        self.__currentValue = self.__currentValue.upper()
        
        # If it is an identifier, we need to check if it is a reserved keyword
        if acceptedTag == Tag.TYPE_IDENTIFIER and Keyword.hasValue(self.__currentValue):
            acceptedTag = Tag[f'KEYWORD_{Keyword[self.__currentValue]}']

        # This helps us to understand what was recognized
        if self.__debug:
            print(f'Accepted tag {acceptedTag} with value {self.__currentValue}')
            print('-' * 20)

        # Handle range tag, we need to split it into integer and dots
        if acceptedTag == Tag.TYPE_RANGE:
            self.__handleRange(self.__currentValue)
            return

        self.__response.register(Token(acceptedTag, self.__currentValue, self.__line))

    def scan(self):
        self.read()
        
        # Read while not EOF
        while(self.__currentChar):
            state = 0
            accepted = None
            self.__currentValue = ''
            # Revise either if acceptant or error state
            while(not self.isTerminalState(state)):
                # Perpare next state
                nextState = self.getTransition(state)

                # This helps us to recognize transitions
                if self.__debug:
                    char = self.__currentChar if self.__currentChar != ' ' else '•'
                    print(f'reading {char} {state} -> {nextState}')

                # We just change state if available
                if nextState is not None:
                    state = nextState

                    acceptedTag = self.__acceptantStates.get(cast(str, state))

                    # We just move forward if not an acceptant state
                    if not acceptedTag:
                        self.__currentValue += self.__currentChar
                        self.read()
                else:
                    # This help us to register any unrecognized token that broke the run
                    if self.__debug:
                        self.__response.register(Token(Tag.UNDEFINED, self.__currentChar, self.__line))
                    break
            if isinstance(state, str):
                accepted = self.__acceptantStates.get(state)

            if (accepted is not None):
                # Check why are we entering the acceptant state, while accepting the tag might change
                if self.__debug:
                    print(f'Entering acceptor by {accepted}')

                self.acceptState(accepted)

            elif (self.__errorStates.get(state) is not None):
                self.handleError(self.__errorStates.get(state) or ErrorState.UNKNOWN_CHARACTER)

            else:
                if self.__debug:
                    print('-' * 20,'> Program finished \n\n')

                # Send an EOF token to recognize that the entire program was read
                self.__response.register(Token(Tag.EOF, 'EOF', self.__line))
                break
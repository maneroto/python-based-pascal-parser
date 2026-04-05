from typing import Mapping, Optional, Callable
from enum import Enum

from TerminalState import AcceptantState, ErrorState
from Lexemes import Symbol, Whitespace

# region Transitions table
class TransitionsTable:
    # Variables used to perform the singleton pattern
    __instance: Optional['TransitionsTable'] = None
    __table: Mapping[tuple[int, Enum | tuple[str, Callable]], Enum | int]

    # Check if a given character is a digit
    @staticmethod
    def isDigit(char: str) -> Optional[str]:
        return char if char.isdigit() else None
    
    # Chech if a given character is a letter
    @staticmethod
    def isAlpha(char: str) -> Optional[str]:
        return char if char.isalpha() else None
    
    # Handle unknown characters
    @staticmethod
    def isUnknown(char: str) -> Optional[str]:
        return char if not char.isalnum() else None
    
    # Obtain next state transition
    def getTransition(self, state, char) -> Optional[Enum | int]:
        if self.__instance is not None:
            # Check for direct character transitions
            if (state, char) in self.__instance.__table:
                return self.__instance.__table[state, char]
            
            # Check for method-based transitions
            for (s, key), transition in self.__instance.__table.items():
                # We want to find a tuple with ('method', Callable) values
                if s == state and isinstance(key, tuple) and key[0] == 'method':
                    method = key[1]
                    # This means that the method applied, so we give its transition
                    if method(char):
                        return transition
                
        return None
    
    def getTable(self) -> Optional[Mapping]:
        if self.__instance is not None:
            return self.__instance.__table
        return None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(TransitionsTable, cls).__new__(cls)
            cls.__instance.__table = {}

            # region State 0
            cls.__instance.__table[0, Whitespace.TAB] = 1
            cls.__instance.__table[0, Whitespace.NEW_LINE] = 1
            cls.__instance.__table[0, Whitespace.CARRIAGE_RETURN] = 1
            cls.__instance.__table[0, Whitespace.BLANK_SPACE] = 1
            cls.__instance.__table[0, ('method', cls.isDigit)] = 2
            cls.__instance.__table[0, ('method', cls.isAlpha)] = 7
            cls.__instance.__table[0, Symbol.UNDERSCORE] = 6
            cls.__instance.__table[0, Symbol.OPEN_BRACKET] = 9
            cls.__instance.__table[0, Symbol.CLOSE_BRACKET] = AcceptantState.CLOSE_BRACKET
            cls.__instance.__table[0, Symbol.PLUS] = AcceptantState.PLUS
            cls.__instance.__table[0, Symbol.MINUS] = AcceptantState.MINUS
            cls.__instance.__table[0, Symbol.ASTERISK] = AcceptantState.ASTERISK
            cls.__instance.__table[0, Symbol.SLASH] = AcceptantState.SLASH
            cls.__instance.__table[0, Symbol.LESSER_THAN] = 13
            cls.__instance.__table[0, Symbol.GREATER_THAN] = 14
            cls.__instance.__table[0, Symbol.EQUAL] = AcceptantState.EQUAL
            cls.__instance.__table[0, Symbol.COLON] = 15
            cls.__instance.__table[0, Symbol.SEMICOLON] = AcceptantState.SEMICOLON
            cls.__instance.__table[0, Symbol.COMMA] = AcceptantState.COMA
            cls.__instance.__table[0, Symbol.SINGLE_QUOTE] = 8
            cls.__instance.__table[0, Symbol.DOT] = AcceptantState.DOT
            cls.__instance.__table[0, Symbol.OPEN_PARENTHESIS] = 10
            cls.__instance.__table[0, Symbol.CLOSE_PARENTHESIS] = AcceptantState.CLOSE_PARENTHESIS
            cls.__instance.__table[0, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.OPEN_SQUARE_BRACKET
            cls.__instance.__table[0, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.CLOSE_SQUARE_BRACKET
            cls.__instance.__table[0, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 1
            cls.__instance.__table[1, Whitespace.TAB] = 1
            cls.__instance.__table[1, Whitespace.NEW_LINE] = 1
            cls.__instance.__table[1, Whitespace.CARRIAGE_RETURN] = 1
            cls.__instance.__table[1, Whitespace.BLANK_SPACE] = 1
            cls.__instance.__table[1, ('method', cls.isDigit)] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, ('method', cls.isAlpha)] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.UNDERSCORE] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.OPEN_BRACKET] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.CLOSE_BRACKET] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.PLUS] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.MINUS] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.ASTERISK] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.SLASH] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.LESSER_THAN] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.GREATER_THAN] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.EQUAL] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.COLON] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.SEMICOLON] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.COMMA] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.SINGLE_QUOTE] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.DOT] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.OPEN_PARENTHESIS] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.CLOSE_PARENTHESIS] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.WHITESPACE
            cls.__instance.__table[1, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 2
            cls.__instance.__table[2, Whitespace.TAB] = AcceptantState.INTEGER
            cls.__instance.__table[2, Whitespace.NEW_LINE] = AcceptantState.INTEGER
            cls.__instance.__table[2, Whitespace.CARRIAGE_RETURN] = AcceptantState.INTEGER
            cls.__instance.__table[2, Whitespace.BLANK_SPACE] = AcceptantState.INTEGER
            cls.__instance.__table[2, ('method', cls.isDigit)] = 2
            cls.__instance.__table[2, ('method', cls.isAlpha)] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.UNDERSCORE] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.OPEN_BRACKET] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.CLOSE_BRACKET] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.PLUS] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.MINUS] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.ASTERISK] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.SLASH] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.LESSER_THAN] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.GREATER_THAN] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.EQUAL] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.COLON] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.SEMICOLON] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.COMMA] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.SINGLE_QUOTE] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.DOT] = 3
            cls.__instance.__table[2, Symbol.OPEN_PARENTHESIS] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.CLOSE_PARENTHESIS] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.INTEGER
            cls.__instance.__table[2, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.INTEGER
            cls.__instance.__table[2, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 3
            cls.__instance.__table[3, Whitespace.TAB] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Whitespace.NEW_LINE] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Whitespace.CARRIAGE_RETURN] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Whitespace.BLANK_SPACE] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, ('method', cls.isDigit)] = 4
            cls.__instance.__table[3, ('method', cls.isAlpha)] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.UNDERSCORE] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.OPEN_BRACKET] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.CLOSE_BRACKET] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.PLUS] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.MINUS] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.ASTERISK] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.SLASH] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.LESSER_THAN] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.GREATER_THAN] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.EQUAL] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.COLON] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.SEMICOLON] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.COMMA] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.SINGLE_QUOTE] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.DOT] = 5
            cls.__instance.__table[3, Symbol.OPEN_PARENTHESIS] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.CLOSE_PARENTHESIS] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.OPEN_SQUARE_BRACKET] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, Symbol.CLOSE_SQUARE_BRACKET] = ErrorState.WRONG_REAL_FORMAT
            cls.__instance.__table[3, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 4
            cls.__instance.__table[4, Whitespace.TAB] = AcceptantState.REAL
            cls.__instance.__table[4, Whitespace.NEW_LINE] = AcceptantState.REAL
            cls.__instance.__table[4, Whitespace.CARRIAGE_RETURN] = AcceptantState.REAL
            cls.__instance.__table[4, Whitespace.BLANK_SPACE] = AcceptantState.REAL
            cls.__instance.__table[4, ('method', cls.isDigit)] = 4
            cls.__instance.__table[4, ('method', cls.isAlpha)] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.UNDERSCORE] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.OPEN_BRACKET] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.CLOSE_BRACKET] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.PLUS] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.MINUS] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.ASTERISK] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.SLASH] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.LESSER_THAN] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.GREATER_THAN] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.EQUAL] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.COLON] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.SEMICOLON] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.COMMA] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.SINGLE_QUOTE] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.DOT] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.OPEN_PARENTHESIS] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.CLOSE_PARENTHESIS] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.REAL
            cls.__instance.__table[4, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.REAL
            cls.__instance.__table[4, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 5
            cls.__instance.__table[5, Whitespace.TAB] = AcceptantState.RANGE
            cls.__instance.__table[5, Whitespace.NEW_LINE] = AcceptantState.RANGE
            cls.__instance.__table[5, Whitespace.CARRIAGE_RETURN] = AcceptantState.RANGE
            cls.__instance.__table[5, Whitespace.BLANK_SPACE] = AcceptantState.RANGE
            cls.__instance.__table[5, ('method', cls.isDigit)] = AcceptantState.RANGE
            cls.__instance.__table[5, ('method', cls.isAlpha)] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.UNDERSCORE] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.OPEN_BRACKET] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.CLOSE_BRACKET] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.PLUS] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.MINUS] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.ASTERISK] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.SLASH] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.LESSER_THAN] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.GREATER_THAN] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.EQUAL] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.COLON] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.SEMICOLON] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.COMMA] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.SINGLE_QUOTE] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.DOT] = 5
            cls.__instance.__table[5, Symbol.OPEN_PARENTHESIS] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.CLOSE_PARENTHESIS] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.RANGE
            cls.__instance.__table[5, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.RANGE
            cls.__instance.__table[5, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 6
            cls.__instance.__table[6, Whitespace.TAB] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Whitespace.NEW_LINE] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Whitespace.CARRIAGE_RETURN] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Whitespace.BLANK_SPACE] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, ('method', cls.isDigit)] = 7
            cls.__instance.__table[6, ('method', cls.isAlpha)] = 7
            cls.__instance.__table[6, Symbol.UNDERSCORE] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.OPEN_BRACKET] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.CLOSE_BRACKET] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.PLUS] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.MINUS] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.ASTERISK] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.SLASH] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.LESSER_THAN] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.GREATER_THAN] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.EQUAL] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.COLON] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.SEMICOLON] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.COMMA] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.SINGLE_QUOTE] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.DOT] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.OPEN_PARENTHESIS] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.CLOSE_PARENTHESIS] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.OPEN_SQUARE_BRACKET] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, Symbol.CLOSE_SQUARE_BRACKET] = ErrorState.WRONG_IDENTIFIER_FORMAT
            cls.__instance.__table[6, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER   

            # region State 7
            cls.__instance.__table[7, Whitespace.TAB] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Whitespace.NEW_LINE] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Whitespace.CARRIAGE_RETURN] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Whitespace.BLANK_SPACE] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, ('method', cls.isDigit)] = 7
            cls.__instance.__table[7, ('method', cls.isAlpha)] = 7
            cls.__instance.__table[7, Symbol.UNDERSCORE] = 7
            cls.__instance.__table[7, Symbol.OPEN_BRACKET] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.CLOSE_BRACKET] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.PLUS] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.MINUS] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.ASTERISK] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.SLASH] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.LESSER_THAN] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.GREATER_THAN] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.EQUAL] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.COLON] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.SEMICOLON] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.COMMA] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.SINGLE_QUOTE] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.DOT] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.OPEN_PARENTHESIS] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.CLOSE_PARENTHESIS] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.IDENTIFIER
            cls.__instance.__table[7, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 8
            cls.__instance.__table[8, Whitespace.TAB] = 8
            cls.__instance.__table[8, Whitespace.NEW_LINE] = ErrorState.UNCLOSED_STRING
            cls.__instance.__table[8, Whitespace.CARRIAGE_RETURN] = ErrorState.UNCLOSED_STRING
            cls.__instance.__table[8, Whitespace.BLANK_SPACE] = 8
            cls.__instance.__table[8, ('method', cls.isDigit)] = 8
            cls.__instance.__table[8, ('method', cls.isAlpha)] = 8
            cls.__instance.__table[8, Symbol.UNDERSCORE] = 8
            cls.__instance.__table[8, Symbol.OPEN_BRACKET] = 8
            cls.__instance.__table[8, Symbol.CLOSE_BRACKET] = 8
            cls.__instance.__table[8, Symbol.PLUS] = 8
            cls.__instance.__table[8, Symbol.MINUS] = 8
            cls.__instance.__table[8, Symbol.ASTERISK] = 8
            cls.__instance.__table[8, Symbol.SLASH] = 8
            cls.__instance.__table[8, Symbol.LESSER_THAN] = 8
            cls.__instance.__table[8, Symbol.GREATER_THAN] = 8
            cls.__instance.__table[8, Symbol.EQUAL] = 8
            cls.__instance.__table[8, Symbol.COLON] = 8
            cls.__instance.__table[8, Symbol.SEMICOLON] = 8
            cls.__instance.__table[8, Symbol.COMMA] = 8
            cls.__instance.__table[8, Symbol.SINGLE_QUOTE] = AcceptantState.STRING
            cls.__instance.__table[8, Symbol.DOT] = 8
            cls.__instance.__table[8, Symbol.OPEN_PARENTHESIS] = 8
            cls.__instance.__table[8, Symbol.CLOSE_PARENTHESIS] = 8
            cls.__instance.__table[8, Symbol.OPEN_SQUARE_BRACKET] = 8
            cls.__instance.__table[8, Symbol.CLOSE_SQUARE_BRACKET] = 8
            cls.__instance.__table[8, ('method', cls.isUnknown)] = 8

            # region State 9
            cls.__instance.__table[9, Whitespace.TAB] = 9
            cls.__instance.__table[9, Whitespace.NEW_LINE] = ErrorState.UNCLOSED_SINGLE_LINE_COMMENT
            cls.__instance.__table[9, Whitespace.CARRIAGE_RETURN] = ErrorState.UNCLOSED_SINGLE_LINE_COMMENT
            cls.__instance.__table[9, Whitespace.BLANK_SPACE] = 9
            cls.__instance.__table[9, ('method', cls.isDigit)] = 9
            cls.__instance.__table[9, ('method', cls.isAlpha)] = 9
            cls.__instance.__table[9, Symbol.UNDERSCORE] = 9
            cls.__instance.__table[9, Symbol.OPEN_BRACKET] = ErrorState.UNCLOSED_SINGLE_LINE_COMMENT
            cls.__instance.__table[9, Symbol.CLOSE_BRACKET] = AcceptantState.SINGLE_LINE_COMMENT
            cls.__instance.__table[9, Symbol.PLUS] = 9
            cls.__instance.__table[9, Symbol.MINUS] = 9
            cls.__instance.__table[9, Symbol.ASTERISK] = 9
            cls.__instance.__table[9, Symbol.SLASH] = 9
            cls.__instance.__table[9, Symbol.LESSER_THAN] = 9
            cls.__instance.__table[9, Symbol.GREATER_THAN] = 9
            cls.__instance.__table[9, Symbol.EQUAL] = 9
            cls.__instance.__table[9, Symbol.COLON] = 9
            cls.__instance.__table[9, Symbol.SEMICOLON] = 9
            cls.__instance.__table[9, Symbol.COMMA] = 9
            cls.__instance.__table[9, Symbol.SINGLE_QUOTE] = 9
            cls.__instance.__table[9, Symbol.DOT] = 9
            cls.__instance.__table[9, Symbol.OPEN_PARENTHESIS] = 9
            cls.__instance.__table[9, Symbol.CLOSE_PARENTHESIS] = 9
            cls.__instance.__table[9, Symbol.OPEN_SQUARE_BRACKET] = 9
            cls.__instance.__table[9, Symbol.CLOSE_SQUARE_BRACKET] = 9
            cls.__instance.__table[9, ('method', cls.isUnknown)] = 9

            # region State 10
            cls.__instance.__table[10, Whitespace.TAB] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Whitespace.NEW_LINE] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Whitespace.CARRIAGE_RETURN] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Whitespace.BLANK_SPACE] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, ('method', cls.isDigit)] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, ('method', cls.isAlpha)] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.UNDERSCORE] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.OPEN_BRACKET] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.CLOSE_BRACKET] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.PLUS] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.MINUS] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.ASTERISK] = 11
            cls.__instance.__table[10, Symbol.SLASH] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.LESSER_THAN] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.GREATER_THAN] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.EQUAL] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.COLON] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.SEMICOLON] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.COMMA] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.SINGLE_QUOTE] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.DOT] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.OPEN_PARENTHESIS] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.CLOSE_PARENTHESIS] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.OPEN_PARENTHESIS
            cls.__instance.__table[10, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.OPEN_PARENTHESIS          
            cls.__instance.__table[10, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 11
            cls.__instance.__table[11, Whitespace.TAB] = 11
            cls.__instance.__table[11, Whitespace.NEW_LINE] = 11
            cls.__instance.__table[11, Whitespace.CARRIAGE_RETURN] = 11
            cls.__instance.__table[11, Whitespace.BLANK_SPACE] = 11
            cls.__instance.__table[11, ('method', cls.isDigit)] = 11
            cls.__instance.__table[11, ('method', cls.isAlpha)] = 11
            cls.__instance.__table[11, Symbol.UNDERSCORE] = 11
            cls.__instance.__table[11, Symbol.OPEN_BRACKET] = 11
            cls.__instance.__table[11, Symbol.CLOSE_BRACKET] = 11
            cls.__instance.__table[11, Symbol.PLUS] = 11
            cls.__instance.__table[11, Symbol.MINUS] = 11
            cls.__instance.__table[11, Symbol.ASTERISK] = 12
            cls.__instance.__table[11, Symbol.SLASH] = 11
            cls.__instance.__table[11, Symbol.LESSER_THAN] = 11
            cls.__instance.__table[11, Symbol.GREATER_THAN] = 11
            cls.__instance.__table[11, Symbol.EQUAL] = 11
            cls.__instance.__table[11, Symbol.COLON] = 11
            cls.__instance.__table[11, Symbol.SEMICOLON] = 11
            cls.__instance.__table[11, Symbol.COMMA] = 11
            cls.__instance.__table[11, Symbol.SINGLE_QUOTE] = 11
            cls.__instance.__table[11, Symbol.DOT] = 11
            cls.__instance.__table[11, Symbol.OPEN_PARENTHESIS] = 14
            cls.__instance.__table[11, Symbol.CLOSE_PARENTHESIS] = 11
            cls.__instance.__table[11, Symbol.OPEN_SQUARE_BRACKET] = 11
            cls.__instance.__table[11, Symbol.CLOSE_SQUARE_BRACKET] = 11
            cls.__instance.__table[11, ('method', cls.isUnknown)] = 11

            # region State 12
            cls.__instance.__table[12, Whitespace.TAB] = 11
            cls.__instance.__table[12, Whitespace.NEW_LINE] = 11
            cls.__instance.__table[12, Whitespace.CARRIAGE_RETURN] = 11
            cls.__instance.__table[12, Whitespace.BLANK_SPACE] = 11
            cls.__instance.__table[12, ('method', cls.isDigit)] = 11
            cls.__instance.__table[12, ('method', cls.isAlpha)] = 11
            cls.__instance.__table[12, Symbol.UNDERSCORE] = 11
            cls.__instance.__table[12, Symbol.OPEN_BRACKET] = 11
            cls.__instance.__table[12, Symbol.CLOSE_BRACKET] = 11
            cls.__instance.__table[12, Symbol.PLUS] = 11
            cls.__instance.__table[12, Symbol.MINUS] = 11
            cls.__instance.__table[12, Symbol.ASTERISK] = 11
            cls.__instance.__table[12, Symbol.SLASH] = 11
            cls.__instance.__table[12, Symbol.LESSER_THAN] = 11
            cls.__instance.__table[12, Symbol.GREATER_THAN] = 11
            cls.__instance.__table[12, Symbol.EQUAL] = 11
            cls.__instance.__table[12, Symbol.COLON] = 11
            cls.__instance.__table[12, Symbol.SEMICOLON] = 11
            cls.__instance.__table[12, Symbol.COMMA] = 11
            cls.__instance.__table[12, Symbol.SINGLE_QUOTE] = 11
            cls.__instance.__table[12, Symbol.DOT] = 11
            cls.__instance.__table[12, Symbol.OPEN_PARENTHESIS] = 11
            cls.__instance.__table[12, Symbol.CLOSE_PARENTHESIS] = AcceptantState.MULTIPLE_LINES_COMMENT
            cls.__instance.__table[12, Symbol.OPEN_SQUARE_BRACKET] = 11
            cls.__instance.__table[12, Symbol.CLOSE_SQUARE_BRACKET] = 11
            cls.__instance.__table[12, ('method', cls.isUnknown)] = 11

            # region State 13
            cls.__instance.__table[13, Whitespace.TAB] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Whitespace.NEW_LINE] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Whitespace.CARRIAGE_RETURN] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Whitespace.BLANK_SPACE] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, ('method', cls.isDigit)] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, ('method', cls.isAlpha)] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.UNDERSCORE] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.OPEN_BRACKET] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.CLOSE_BRACKET] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.PLUS] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.MINUS] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.ASTERISK] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.SLASH] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.LESSER_THAN] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.GREATER_THAN] = AcceptantState.NOT_EQUAL
            cls.__instance.__table[13, Symbol.EQUAL] = AcceptantState.LESSER_EQUAL
            cls.__instance.__table[13, Symbol.COLON] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.SEMICOLON] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.COMMA] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.SINGLE_QUOTE] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.DOT] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.OPEN_PARENTHESIS] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.CLOSE_PARENTHESIS] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.LESSER_THAN
            cls.__instance.__table[13, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 14
            cls.__instance.__table[14, Whitespace.TAB] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Whitespace.NEW_LINE] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Whitespace.CARRIAGE_RETURN] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Whitespace.BLANK_SPACE] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, ('method', cls.isDigit)] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, ('method', cls.isAlpha)] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.UNDERSCORE] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.OPEN_BRACKET] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.CLOSE_BRACKET] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.PLUS] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.MINUS] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.ASTERISK] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.SLASH] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.LESSER_THAN] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.GREATER_THAN] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.EQUAL] = AcceptantState.GREATER_EQUAL
            cls.__instance.__table[14, Symbol.COLON] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.SEMICOLON] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.COMMA] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.SINGLE_QUOTE] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.DOT] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.OPEN_PARENTHESIS] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.CLOSE_PARENTHESIS] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.GREATER_THAN
            cls.__instance.__table[14, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

            # region State 15
            cls.__instance.__table[15, Whitespace.TAB] = AcceptantState.COLON
            cls.__instance.__table[15, Whitespace.NEW_LINE] = AcceptantState.COLON
            cls.__instance.__table[15, Whitespace.CARRIAGE_RETURN] = AcceptantState.COLON
            cls.__instance.__table[15, Whitespace.BLANK_SPACE] = AcceptantState.COLON
            cls.__instance.__table[15, ('method', cls.isDigit)] = AcceptantState.COLON
            cls.__instance.__table[15, ('method', cls.isAlpha)] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.UNDERSCORE] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.OPEN_BRACKET] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.CLOSE_BRACKET] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.PLUS] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.MINUS] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.ASTERISK] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.SLASH] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.LESSER_THAN] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.GREATER_THAN] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.EQUAL] = AcceptantState.ASSIGNMENT
            cls.__instance.__table[15, Symbol.COLON] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.SEMICOLON] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.COMMA] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.SINGLE_QUOTE] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.DOT] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.OPEN_PARENTHESIS] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.CLOSE_PARENTHESIS] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.OPEN_SQUARE_BRACKET] = AcceptantState.COLON
            cls.__instance.__table[15, Symbol.CLOSE_SQUARE_BRACKET] = AcceptantState.COLON
            cls.__instance.__table[15, ('method', cls.isUnknown)] = ErrorState.UNKNOWN_CHARACTER

        return cls.__instance
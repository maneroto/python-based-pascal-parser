from enum import StrEnum, unique

@unique
class Keyword(StrEnum):
    PROGRAM = "PROGRAM"
    PROCEDURE = "PROCEDURE"
    FUNCTION = "FUNCTION"
    BEGIN = "BEGIN"
    END = "END"
    VAR = "VAR"
    INTEGER = "INTEGER"
    REAL = "REAL"
    STRING = "STRING"
    ARRAY  = "ARRAY"
    OF  = "OF"
    IF  = "IF"
    THEN  = "THEN"
    ELSE  = "ELSE"
    REPEAT  = "REPEAT"
    UNTIL  = "UNTIL"
    FOR  = "FOR"
    TO  = "TO"
    DO  = "DO"
    READLN  = "READLN"
    WRITELN  = "WRITELN"

    @classmethod
    def hasValue(cls, value) -> bool:
        return value in cls._value2member_map_ 

@unique
class Symbol(StrEnum):
    PLUS = "+"
    MINUS = "-"
    ASTERISK = "*"
    SLASH = "/"
    LESSER_THAN = "<"
    GREATER_THAN = ">"
    EQUAL = "="
    COLON = ":"
    SEMICOLON = ";"
    COMMA = ","
    SINGLE_QUOTE = "'"
    DOT = "."
    OPEN_PARENTHESIS = "("
    CLOSE_PARENTHESIS = ")"
    OPEN_SQUARE_BRACKET = "["
    CLOSE_SQUARE_BRACKET = "]"
    OPEN_BRACKET = "{"
    CLOSE_BRACKET = "}"
    UNDERSCORE = '_'
    
    @classmethod
    def hasValue(cls, value) -> bool:
        return value in cls._value2member_map_ 

@unique
class Whitespace(StrEnum):
    BLANK_SPACE = ' '
    NEW_LINE = '\n'
    CARRIAGE_RETURN = '\r'
    TAB = '\t'

    @classmethod
    def hasValue(cls, value) -> bool:
        return value in cls._value2member_map_ 
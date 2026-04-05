from Tag import Tag
from Token import Token

# region SymbolTables
# To improve response handling, we create an entire response class
class SymbolTables:
    __tokens: list[Token]
    __identifiers: set[Token]
    __strings: set[Token]
    __integers: set[Token]
    __reals: set[Token]

    def __init__(self):
        self.__tokens = []
        self.__identifiers = set()
        self.__strings = set()
        self.__integers = set()
        self.__reals = set()

    def getTokens(self) -> list[Token]:
        return self.__tokens
    
    def getIdentifiers(self) -> set[Token]:
        return self.__identifiers
    
    def getStrings(self) -> set[Token]:
        return self.__strings
    
    def getIntegers(self) -> set[Token]:
        return self.__integers
    
    def getReals(self) -> set[Token]:
        return self.__reals
    
    # Register in tokens and in corresponding table        
    def register(self, token: Token) -> None:
        # If given token is an integer or a real, create one that has the right types
        if token.getTag() == Tag.TYPE_INTEGER:
            token = Token(Tag.TYPE_INTEGER, int(token.getValue()), token.getLine())

        if token.getTag() == Tag.TYPE_REAL:
            token = Token(Tag.TYPE_REAL, float(token.getValue()), token.getLine())

        # Our table recognizes whitespaces, but our language does nothing with them, lets ignore them
        if token.getTag() != Tag.WHITESPACE:
            # Our table recognizes comments, but our language does nothing with them, lets ignore them
            if token.getTag() != Tag.COMMENT_SINGLE_LINE and token.getTag() != Tag.COMMENT_MULTIPLE_LINES:
                self.__tokens.append(token)

        # Register the required tags in the corresponding symbol tables
        if token.getTag() == Tag.TYPE_IDENTIFIER:
            self.__identifiers.add(token)

        elif token.getTag() == Tag.TYPE_STRING:
            self.__strings.add(token)

        elif token.getTag() == Tag.TYPE_INTEGER:
            self.__integers.add(token)
        
        elif token.getTag() == Tag.TYPE_REAL:
            self.__reals.add(token)
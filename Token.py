from Tag import Tag

class Token:
    __tag: Tag = Tag.EOF
    __value: str | int | float
    __scope: str = 'global'
    __line: int = 0
    
    def __init__(self, tagId: Tag, val: str | int | float, line: int = 0):
        self.__tag = tagId
        self.__value = val
        self.__line = line
    
    # Get the token id
    def getTag(self) -> Tag:
        return self.__tag
    
    def setScope(self, scope: str):
        self.__scope = scope

    def getScope(self) -> str:
        return self.__scope
    
    # Get the line where the token was found
    def getLine(self) -> int:
        return self.__line
    
    # Get the stored token value
    def getValue(self) -> str | int | float:
        return self.__value
    
    # The tokens are the same if the id's and values match
    def __eq__(self, other) -> bool:
        if not isinstance(other, Token):
            return NotImplemented
        return self.__tag == other.__tag and self.__value == other.__value
    
    # We just hash the id and its value combined
    def __hash__(self) -> int:
        return hash((self.__tag, self.__value))
    
    # Give print formatting to tokens according to types
    def __str__(self) -> str:
        if self.__tag == Tag.TYPE_INTEGER:
            return f"<line {self.__line}, Tag {Tag.TYPE_INTEGER}, integer> {self.__value}"
        
        elif self.__tag == Tag.TYPE_REAL:
            return f"<line {self.__line}, Tag {Tag.TYPE_REAL}, real> {self.__value}"
        
        elif self.__tag == Tag.TYPE_STRING:
            return f"<line {self.__line}, Tag {Tag.TYPE_STRING}, string> {self.__value}"
        
        elif self.__tag == Tag.TYPE_IDENTIFIER:
            return f"<line {self.__line}, Scope {self.__scope}, Tag {Tag.TYPE_IDENTIFIER}, identifier> {str(self.__value)}"
        
        elif self.__tag == Tag.COMMENT_SINGLE_LINE:
            return f"<line {self.__line}, Tag {Tag.COMMENT_SINGLE_LINE}, sl-comment> {str(self.__value)}"
        
        elif self.__tag == Tag.COMMENT_MULTIPLE_LINES: 
            return f"<line {self.__line}, Tag {Tag.COMMENT_MULTIPLE_LINES}, ml-comment> {str(self.__value)}"

        elif self.__tag == Tag.WHITESPACE: 
            if self.__value == ' ':
                return f"<line {self.__line}, Tag {Tag.WHITESPACE}, blank-space>"
            elif self.__value == '\t':
                return f"<line {self.__line}, Tag {Tag.WHITESPACE}, tab>"
            elif self.__value == '\r':
                return f"<line {self.__line}, Tag {Tag.WHITESPACE}, carriage-return>"
            else:
                return f"<line {self.__line}, Tag {Tag.WHITESPACE}, new-line>"
                                                        
        # Any other token
        else:
            return f"<line {self.__line}, Tag {self.__tag}> {self.__value}"
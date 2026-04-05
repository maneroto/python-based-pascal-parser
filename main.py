import sys

from Lexer import Lexer, Token
from Tag import Tag
from SymbolTables import SymbolTables
from Parser import Parser

# Helper function to print the values contained in a given set
def printSet(tokens: set[Token], token_type: str):
	entries = 1
	print('▬' * 70)
	print(f"{token_type} Tokens")
	print(f"{'Entry':<10} {'Value':<20} {'Type':<20} {'Scope':<20}")
	print('-' * 70)
	# Print the tokens formatted as a table
	for token in tokens:
		print(f"{entries:<10} {str(token.getValue().__str__()):<20} {str(type(token.getValue())):<20} {token.getScope()}")
		
		entries += 1
	
	print('▬' * 70)
	print()

# Print the given results
def printResults(result: SymbolTables):
	for token in result.getTokens():
		print(token.__str__())

	printSet(result.getIdentifiers(), 'Identifier')
	printSet(result.getIntegers(), 'Integer')
	printSet(result.getReals(), 'Real')
	printSet(result.getStrings(), 'String')

	
if __name__ == '__main__':
	if len(sys.argv) < 2:
		print("Usage: python main.py <file_path>")
		sys.exit(1)

	file_path = sys.argv[1]
	
	symbolTables = SymbolTables()
	
	lexer = Lexer(file_path, symbolTables)

	lexer.scan()
	
	parser = Parser(symbolTables)
	
	parser.parse()
	print("Parsing completed successfully!")
	
	printResults(symbolTables)
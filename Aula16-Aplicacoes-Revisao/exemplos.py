# -*- coding: utf-8 -*-
# Exemplos de Implementação - Aula 16: Aplicações em Compiladores

"""
MINI-COMPILADOR EDUCACIONAL
Demonstra aplicação prática de:
- Expressões Regulares (Análise Léxica)
- Gramáticas Livres de Contexto (Análise Sintática)
- Tabela de Símbolos (Análise Semântica)
"""

import re
from enum import Enum
from typing import List, Optional, Any
from dataclasses import dataclass


# ===== ANÁLISE LÉXICA =====

class TokenType(Enum):
    # Palavras-chave
    VAR = 'VAR'
    PRINT = 'PRINT'
    IF = 'IF'
    ELSE = 'ELSE'
    WHILE = 'WHILE'
    
    # Literais
    NUMBER = 'NUMBER'
    IDENTIFIER = 'IDENTIFIER'
    
    # Operadores
    PLUS = 'PLUS'
    MINUS = 'MINUS'
    MULTIPLY = 'MULTIPLY'
    DIVIDE = 'DIVIDE'
    ASSIGN = 'ASSIGN'
    EQUALS = 'EQUALS'
    LESS = 'LESS'
    GREATER = 'GREATER'
    
    # Delimitadores
    LPAREN = 'LPAREN'
    RPAREN = 'RPAREN'
    LBRACE = 'LBRACE'
    RBRACE = 'RBRACE'
    SEMICOLON = 'SEMICOLON'
    
    # Especiais
    EOF = 'EOF'
    NEWLINE = 'NEWLINE'


@dataclass
class Token:
    type: TokenType
    value: Any
    line: int
    column: int
    
    def __repr__(self):
        return f"Token({self.type.name}, {self.value!r}, {self.line}:{self.column})"


class Lexer:
    """Analisador Léxico - Transforma código em tokens"""
    
    # Expressões regulares para cada tipo de token
    # IMPORTANTE: Ordem importa! Padrões mais específicos primeiro
    TOKEN_SPECIFICATION = [
        ('COMMENT',     r'//[^\n]*'),               # Comentários (ANTES de DIVIDE!)
        ('NUMBER',      r'\d+(\.\d+)?'),           # Números
        ('EQUALS',      r'=='),                     # Igualdade (ANTES de ASSIGN!)
        ('IDENTIFIER',  r'[a-zA-Z_][a-zA-Z0-9_]*'), # Identificadores
        ('ASSIGN',      r'='),                      # Atribuição
        ('LESS',        r'<'),                      # Menor que
        ('GREATER',     r'>'),                      # Maior que
        ('PLUS',        r'\+'),                     # Adição
        ('MINUS',       r'-'),                      # Subtração
        ('MULTIPLY',    r'\*'),                     # Multiplicação
        ('DIVIDE',      r'/'),                      # Divisão
        ('LPAREN',      r'\('),                     # (
        ('RPAREN',      r'\)'),                     # )
        ('LBRACE',      r'\{'),                     # {
        ('RBRACE',      r'\}'),                     # }
        ('SEMICOLON',   r';'),                      # ;
        ('NEWLINE',     r'\n'),                     # Nova linha
        ('SKIP',        r'[ \t]+'),                 # Espaços
        ('MISMATCH',    r'.'),                      # Qualquer outro caractere
    ]
    
    # Palavras-chave
    KEYWORDS = {
        'var': TokenType.VAR,
        'print': TokenType.PRINT,
        'if': TokenType.IF,
        'else': TokenType.ELSE,
        'while': TokenType.WHILE,
    }
    
    def __init__(self, source_code: str):
        self.source = source_code
        self.tokens = []
        self.line = 1
        self.column = 1
    
    def tokenize(self) -> List[Token]:
        """Converte código fonte em lista de tokens"""
        # Compila regex combinada
        token_regex = '|'.join(f'(?P<{name}>{pattern})' 
                              for name, pattern in self.TOKEN_SPECIFICATION)
        
        for match in re.finditer(token_regex, self.source):
            token_type = match.lastgroup
            token_value = match.group()
            
            if token_type == 'NUMBER':
                token_value = float(token_value) if '.' in token_value else int(token_value)
                self.tokens.append(Token(TokenType.NUMBER, token_value, self.line, self.column))
            
            elif token_type == 'IDENTIFIER':
                # Verifica se é palavra-chave
                if token_value in self.KEYWORDS:
                    token_type_enum = self.KEYWORDS[token_value]
                else:
                    token_type_enum = TokenType.IDENTIFIER
                self.tokens.append(Token(token_type_enum, token_value, self.line, self.column))
            
            elif token_type == 'NEWLINE':
                self.line += 1
                self.column = 1
                continue
            
            elif token_type in ('SKIP', 'COMMENT'):
                pass  # Ignora espaços e comentários
            
            elif token_type == 'MISMATCH':
                raise SyntaxError(f"Caractere invalido '{token_value}' na linha {self.line}:{self.column}")
            
            else:
                # Outros tokens
                token_type_enum = TokenType[token_type]
                self.tokens.append(Token(token_type_enum, token_value, self.line, self.column))
            
            self.column += len(match.group())
        
        # Adiciona EOF
        self.tokens.append(Token(TokenType.EOF, None, self.line, self.column))
        return self.tokens


# ===== ANÁLISE SINTÁTICA =====

# Nós da Árvore Sintática Abstrata (AST)

@dataclass
class ASTNode:
    pass


@dataclass
class NumberNode(ASTNode):
    value: float


@dataclass
class VariableNode(ASTNode):
    name: str


@dataclass
class BinaryOpNode(ASTNode):
    operator: str
    left: ASTNode
    right: ASTNode


@dataclass
class AssignmentNode(ASTNode):
    variable: str
    expression: ASTNode


@dataclass
class PrintNode(ASTNode):
    expression: ASTNode


@dataclass
class BlockNode(ASTNode):
    statements: List[ASTNode]


class Parser:
    """
    Analisador Sintático - Converte tokens em AST
    
    Gramática:
        programa → declaração* EOF
        declaração → 'var' ID '=' expressão ';'
                   | 'print' expressão ';'
        expressão → termo (('+' | '-') termo)*
        termo → fator (('*' | '/') fator)*
        fator → NUMBER | ID | '(' expressão ')'
    """
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.current = 0
    
    def peek(self) -> Token:
        """Retorna token atual sem consumi-lo"""
        return self.tokens[self.current]
    
    def advance(self) -> Token:
        """Consome e retorna token atual"""
        token = self.tokens[self.current]
        self.current += 1
        return token
    
    def expect(self, token_type: TokenType) -> Token:
        """Consome token esperado ou lanca erro"""
        token = self.peek()
        if token.type != token_type:
            raise SyntaxError(f"Esperado {token_type.name}, encontrado {token.type.name} "
                            f"na linha {token.line}:{token.column}")
        return self.advance()
    
    def parse(self) -> BlockNode:
        """Ponto de entrada do parser"""
        statements = []
        while self.peek().type != TokenType.EOF:
            statements.append(self.parse_statement())
        return BlockNode(statements)
    
    def parse_statement(self) -> ASTNode:
        """Analisa uma declaracao"""
        token = self.peek()
        
        if token.type == TokenType.VAR:
            return self.parse_var_declaration()
        elif token.type == TokenType.PRINT:
            return self.parse_print_statement()
        else:
            raise SyntaxError(f"Declaracao invalida na linha {token.line}:{token.column}")
    
    def parse_var_declaration(self) -> AssignmentNode:
        """var ID = expressão;"""
        self.expect(TokenType.VAR)
        var_name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.ASSIGN)
        expr = self.parse_expression()
        self.expect(TokenType.SEMICOLON)
        return AssignmentNode(var_name, expr)
    
    def parse_print_statement(self) -> PrintNode:
        """print expressão;"""
        self.expect(TokenType.PRINT)
        expr = self.parse_expression()
        self.expect(TokenType.SEMICOLON)
        return PrintNode(expr)
    
    def parse_expression(self) -> ASTNode:
        """expressão → termo (('+' | '-') termo)*"""
        left = self.parse_term()
        
        while self.peek().type in (TokenType.PLUS, TokenType.MINUS):
            op = self.advance()
            right = self.parse_term()
            left = BinaryOpNode(op.value, left, right)
        
        return left
    
    def parse_term(self) -> ASTNode:
        """termo → fator (('*' | '/') fator)*"""
        left = self.parse_factor()
        
        while self.peek().type in (TokenType.MULTIPLY, TokenType.DIVIDE):
            op = self.advance()
            right = self.parse_factor()
            left = BinaryOpNode(op.value, left, right)
        
        return left
    
    def parse_factor(self) -> ASTNode:
        """fator -> NUMBER | ID | '(' expressao ')'"""
        token = self.peek()
        
        if token.type == TokenType.NUMBER:
            self.advance()
            return NumberNode(token.value)
        
        elif token.type == TokenType.IDENTIFIER:
            self.advance()
            return VariableNode(token.value)
        
        elif token.type == TokenType.LPAREN:
            self.advance()
            expr = self.parse_expression()
            self.expect(TokenType.RPAREN)
            return expr
        
        else:
            raise SyntaxError(f"Fator invalido na linha {token.line}:{token.column}")


# ===== INTERPRETADOR =====

class Interpreter:
    """Interpretador - Executa a AST"""
    
    def __init__(self):
        self.variables = {}  # Tabela de símbolos simples
    
    def interpret(self, node: ASTNode) -> Any:
        """Interpreta um nó da AST"""
        
        if isinstance(node, BlockNode):
            for statement in node.statements:
                self.interpret(statement)
        
        elif isinstance(node, NumberNode):
            return node.value
        
        elif isinstance(node, VariableNode):
            if node.name not in self.variables:
                raise NameError(f"Variavel '{node.name}' nao declarada")
            return self.variables[node.name]
        
        elif isinstance(node, BinaryOpNode):
            left = self.interpret(node.left)
            right = self.interpret(node.right)
            
            if node.operator == '+':
                return left + right
            elif node.operator == '-':
                return left - right
            elif node.operator == '*':
                return left * right
            elif node.operator == '/':
                if right == 0:
                    raise ZeroDivisionError("Divisao por zero")
                return left / right
        
        elif isinstance(node, AssignmentNode):
            value = self.interpret(node.expression)
            self.variables[node.variable] = value
            return value
        
        elif isinstance(node, PrintNode):
            value = self.interpret(node.expression)
            print(f"Output: {value}")
            return value


# ===== EXEMPLO DE USO =====

def compile_and_run(source_code: str):
    """Pipeline completo: Lexico -> Sintatico -> Interpretacao"""
    
    print("=" * 70)
    print("CODIGO FONTE:")
    print("=" * 70)
    print(source_code)
    
    # Analise Lexica
    print("\n" + "=" * 70)
    print("ANALISE LEXICA (Tokens):")
    print("=" * 70)
    lexer = Lexer(source_code)
    tokens = lexer.tokenize()
    for token in tokens[:-1]:  # Nao mostra EOF
        print(f"  {token}")
    
    # Analise Sintatica
    print("\n" + "=" * 70)
    print("ANALISE SINTATICA (AST):")
    print("=" * 70)
    parser = Parser(tokens)
    ast = parser.parse()
    print(f"  {ast}")
    
    # Interpretacao
    print("\n" + "=" * 70)
    print("EXECUCAO:")
    print("=" * 70)
    interpreter = Interpreter()
    interpreter.interpret(ast)
    
    print("\n" + "=" * 70)
    print("VARIAVEIS FINAIS:")
    print("=" * 70)
    for var, value in interpreter.variables.items():
        print(f"  {var} = {value}")


# ===== EXEMPLOS =====

if __name__ == "__main__":
    print("=" * 70)
    print("MINI-COMPILADOR - DEMONSTRAÇÃO")
    print("=" * 70)
    
    # Exemplo 1: Basico
    print("\n\nEXEMPLO 1: Programa Basico")
    programa1 = """
var x = 10;
var y = 20;
var z = x + y;
print z;
"""
    compile_and_run(programa1)
    
    # Exemplo 2: Expressoes complexas
    print("\n\n" + "=" * 70)
    print("EXEMPLO 2: Expressoes Complexas")
    programa2 = """
var a = 5;
var b = 3;
var c = a * b + 10;
print c;
var d = (a + b) * 2;
print d;
"""
    compile_and_run(programa2)
    
    # Exemplo 3: Precedencia de operadores
    print("\n\n" + "=" * 70)
    print("EXEMPLO 3: Precedencia de Operadores")
    programa3 = """
var result = 2 + 3 * 4;
print result;
"""
    compile_and_run(programa3)
    
    # Exemplo 4: Com comentarios
    print("\n\n" + "=" * 70)
    print("EXEMPLO 4: Com Comentarios")
    programa4 = """
// Este eh um comentario
var x = 100;  // Define x
var y = x / 2;  // Divide por 2
print y;  // Imprime resultado
"""
    compile_and_run(programa4)
    
    # Resumo Final
    print("\n\n" + "=" * 70)
    print("RESUMO: FASES DO COMPILADOR")
    print("=" * 70)
    print("""
    1. ANALISE LEXICA (Lexer):
       - Usa Expressoes Regulares
       - Converte codigo em tokens
       - Remove espacos e comentarios
       - Aplicacao: Automatos Finitos
    
    2. ANALISE SINTATICA (Parser):
       - Usa Gramaticas Livres de Contexto
       - Converte tokens em AST
       - Verifica estrutura do programa
       - Aplicacao: Automatos de Pilha
    
    3. ANALISE SEMANTICA:
       - Verifica tipos, escopos
       - Usa Tabela de Simbolos
       - Nao implementado completamente neste exemplo
    
    4. INTERPRETACAO/GERACAO DE CODIGO:
       - Executa ou compila AST
       - Neste exemplo: interpretacao direta
    
    CONCEITOS DE LINGUAGENS FORMAIS APLICADOS:
    [OK] Expressoes Regulares (tokens)
    [OK] Gramaticas Livres de Contexto (sintaxe)
    [OK] Arvores de Derivacao (AST)
    [OK] Reconhecimento de Linguagens
    """)

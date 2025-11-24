# Exercícios - Aula 16: Aplicações em Compiladores e Revisão

## Parte 1: Aplicações em Compiladores

### 1. Análise Léxica

**Exercício 1.1**: Escreva expressões regulares para os seguintes tokens:

a) Palavras-chave: `if`, `else`, `while`, `for`, `return`

b) Identificadores: começam com letra ou underscore, seguidos de letras, dígitos ou underscores

c) Números inteiros: sequências de dígitos

d) Números de ponto flutuante: opcionalmente com sinal, parte inteira, ponto, parte decimal, expoente opcional

e) Strings: entre aspas duplas, com escape de caracteres

f) Comentários de linha: começam com `//` até o fim da linha

g) Comentários de bloco: entre `/*` e `*/`

---

**Exercício 1.2**: Implemente um tokenizador em Python:

```python
import re

class Token:
    def __init__(self, type, value, line, column):
        self.type = type
        self.value = value
        self.line = line
        self.column = column
    
    def __repr__(self):
        return f"Token({self.type}, {self.value!r}, {self.line}:{self.column})"

class Lexer:
    # Defina os padrões de tokens
    TOKEN_PATTERNS = [
        # Adicione seus padrões aqui
        # ('TIPO', r'regex'),
    ]
    
    def __init__(self, source_code):
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1
    
    def tokenize(self):
        """Retorna lista de tokens"""
        tokens = []
        # Implemente aqui
        return tokens

# Teste
codigo = """
x = 10
if x > 5:
    print("maior")
"""

lexer = Lexer(codigo)
tokens = lexer.tokenize()
for token in tokens:
    print(token)
```

---

**Exercício 1.3**: Construa um AFD que reconheça números de ponto flutuante válidos:
- Exemplos válidos: `123`, `123.45`, `1.23e10`, `1.23e-10`, `+123.45`, `-1.23e+10`
- Exemplos inválidos: `.123`, `123.`, `123e`, `1.2.3`

---

### 2. Análise Sintática

**Exercício 2.1**: Escreva uma gramática livre de contexto para:

a) Expressões aritméticas com `+`, `-`, `*`, `/`, `%` e parênteses, respeitando precedência

b) Comandos if-else:
```
if (condição) comando
if (condição) comando else comando
```

c) Blocos de código:
```
{
    comando1
    comando2
    ...
}
```

d) Declarações de variáveis:
```
tipo identificador;
tipo identificador = expressão;
```

---

**Exercício 2.2**: Para a gramática abaixo:

```
E → E + T | T
T → T * F | F
F → (E) | num | id
```

a) Mostre a árvore de derivação para: `2 + 3 * 4`

b) Mostre a árvore de derivação para: `(a + b) * c`

c) Esta gramática é ambígua? Por quê?

---

**Exercício 2.3**: Implemente um parser recursivo descendente:

```python
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0
    
    def peek(self):
        """Retorna token atual sem consumi-lo"""
        if self.current < len(self.tokens):
            return self.tokens[self.current]
        return None
    
    def consume(self, expected_type=None):
        """Consome e retorna token atual"""
        token = self.peek()
        if expected_type and token.type != expected_type:
            raise SyntaxError(f"Esperado {expected_type}, encontrado {token.type}")
        self.current += 1
        return token
    
    def parse_expression(self):
        """E → T (('+' | '-') T)*"""
        # Implemente aqui
        pass
    
    def parse_term(self):
        """T → F (('*' | '/') F)*"""
        # Implemente aqui
        pass
    
    def parse_factor(self):
        """F → num | id | '(' E ')'"""
        # Implemente aqui
        pass

# Teste
tokens = [
    Token('NUMBER', 2, 1, 1),
    Token('PLUS', '+', 1, 3),
    Token('NUMBER', 3, 1, 5),
    Token('TIMES', '*', 1, 7),
    Token('NUMBER', 4, 1, 9),
]

parser = Parser(tokens)
ast = parser.parse_expression()
print(ast)
```

---

**Exercício 2.4**: Converta as gramáticas para Forma Normal de Chomsky:

a)
```
S → AB | a
A → aA | ε
B → bB | b
```

b)
```
S → aSb | SS | ε
```

---

**Exercício 2.5**: Use o algoritmo CYK para verificar se as strings pertencem à linguagem:

Gramática (em FNC):
```
S → AB | BC
A → BA | a
B → CC | b
C → AB | a
```

Strings para testar:
- a) `baaba`
- b) `baba`
- c) `aabbaa`

---

### 3. Análise Semântica

**Exercício 3.1**: Implemente uma tabela de símbolos:

```python
class SymbolTable:
    def __init__(self):
        self.scopes = [{}]
    
    def enter_scope(self):
        """Entra em novo escopo"""
        # Implemente
        pass
    
    def exit_scope(self):
        """Sai do escopo atual"""
        # Implemente
        pass
    
    def define(self, name, symbol_info):
        """Define símbolo no escopo atual"""
        # Implemente
        pass
    
    def lookup(self, name):
        """Busca símbolo em todos os escopos"""
        # Implemente
        pass
    
    def is_defined_in_current_scope(self, name):
        """Verifica se símbolo está no escopo atual"""
        # Implemente
        pass

# Teste
st = SymbolTable()

# Escopo global
st.define('x', {'type': 'int', 'value': 10})

st.enter_scope()  # Entra em função
st.define('y', {'type': 'int', 'value': 20})
st.define('x', {'type': 'float', 'value': 3.14})  # Shadowing

print(st.lookup('x'))  # Deve retornar float
print(st.lookup('y'))  # Deve retornar int

st.exit_scope()  # Sai da função
print(st.lookup('x'))  # Deve retornar int do escopo global
```

---

**Exercício 3.2**: Implemente verificação de tipos:

```python
class TypeChecker:
    def __init__(self, symbol_table):
        self.symbol_table = symbol_table
    
    def check_expression(self, expr):
        """Verifica tipo de expressão e retorna o tipo"""
        if expr.type == 'NUMBER':
            return 'int'
        elif expr.type == 'VARIABLE':
            symbol = self.symbol_table.lookup(expr.name)
            return symbol['type']
        elif expr.type == 'BINARY_OP':
            left_type = self.check_expression(expr.left)
            right_type = self.check_expression(expr.right)
            
            if left_type != right_type:
                raise TypeError(f"Incompatibilidade de tipos: {left_type} e {right_type}")
            
            return left_type
        # Adicione outros casos
```

---

## Parte 2: Revisão Geral

### 4. Linguagens Regulares

**Exercício 4.1**: Construa AFDs para as linguagens:

a) L = {w | w contém pelo menos dois 'a's}

b) L = {w | w tem número par de 0s e número ímpar de 1s}

c) L = {w | w representa número binário divisível por 5}

d) L = {w | w não contém a substring "010"}

---

**Exercício 4.2**: Converta as expressões regulares para AFN:

a) `(a|b)*abb(a|b)*`

b) `(0|1)*00(0|1)*11(0|1)*`

c) `a*b(a|b)*`

---

**Exercício 4.3**: Use o Pumping Lemma para provar que as linguagens NÃO são regulares:

a) L = {0^n 1^n | n ≥ 0}

b) L = {ww | w ∈ {a, b}*}

c) L = {a^p | p é primo}

---

**Exercício 4.4**: Minimize os AFDs:

a)
```
Estados: {q0, q1, q2, q3, q4}
Inicial: q0
Finais: {q2, q4}
Transições:
  δ(q0, a) = q1    δ(q0, b) = q2
  δ(q1, a) = q3    δ(q1, b) = q4
  δ(q2, a) = q1    δ(q2, b) = q2
  δ(q3, a) = q3    δ(q3, b) = q4
  δ(q4, a) = q3    δ(q4, b) = q4
```

---

### 5. Linguagens Livres de Contexto

**Exercício 5.1**: Escreva GLCs para:

a) L = {a^n b^m c^n | n, m ≥ 0}

b) L = {w ∈ {a, b}* | w = w^R} (palíndromos)

c) L = {a^i b^j c^k | i ≠ j ou j ≠ k}

d) L = {w ∈ {(, ), [, ]}* | w é bem balanceado}

---

**Exercício 5.2**: Use o Pumping Lemma para GLC para provar que não é LLC:

a) L = {a^n b^n c^n | n ≥ 0}

b) L = {a^i b^j c^k | i < j < k}

c) L = {ww | w ∈ {a, b}*}

---

**Exercício 5.3**: Determine se as gramáticas são ambíguas:

a)
```
S → S + S | S * S | (S) | a
```

b)
```
S → if E then S | if E then S else S | other
E → cond
```

c) Se ambígua, reescreva de forma não ambígua.

---

### 6. Máquinas de Turing e Decidibilidade

**Exercício 6.1**: Desenhe MT que computa:

a) f(w) = ww (duplica string)

b) f(w) = w^R (inverte string)

c) f(n, m) = n + m (soma de números binários)

---

**Exercício 6.2**: Prove que são indecidíveis por redução:

a) HALT_TM = {⟨M, w⟩ | M para em w}

b) INFINITE_TM = {⟨M⟩ | L(M) é infinita}

c) ALL_TM = {⟨M⟩ | L(M) = Σ*}

d) STATE_ENTRY_TM = {⟨M, q⟩ | M entra no estado q para algum input}

---

**Exercício 6.3**: Use o Teorema de Rice para determinar decidibilidade:

a) {⟨M⟩ | L(M) contém strings de comprimento ímpar}

b) {⟨M⟩ | M tem pelo menos 10 estados}

c) {⟨M⟩ | L(M) é livre de contexto}

d) {⟨M⟩ | M sempre para em menos de 100 passos para inputs de tamanho ≤ 10}

---

### 7. Teses de Church e Turing

**Exercício 7.1**: Questões conceituais:

a) Explique a Tese de Church-Turing. Por que não é um teorema?

b) Liste 5 modelos de computação equivalentes a MT.

c) Computação quântica viola a Tese? Explique.

d) O que significa "Turing-completo"?

---

**Exercício 7.2**: Determine se são Turing-completos:

a) Python

b) HTML + CSS

c) SQL (padrão)

d) Excel (sem macros)

e) Game of Life (Conway)

f) Regex PCRE

---

## Parte 3: Exercícios Integrados

### 8. Projeto Mini-Compilador

Implemente um mini-compilador para uma linguagem simples com:

**Sintaxe**:
```
programa := declaração*
declaração := 'var' ID '=' expressão ';'
            | 'print' expressão ';'
expressão := termo (('+' | '-') termo)*
termo := fator (('*' | '/') fator)*
fator := ID | NUMBER | '(' expressão ')'
```

**Componentes**:
1. Analisador Léxico (Lexer)
2. Analisador Sintático (Parser)
3. Interpretador ou Gerador de Código

**Exemplo de programa**:
```
var x = 10;
var y = x + 5;
print y * 2;
```

---

### 9. Questões de Múltipla Escolha

**9.1** Qual linguagem NÃO é regular?
- a) L = {a^n | n ≥ 0}
- b) L = {a^n b^n | n ≥ 0}
- c) L = {w | w contém 'ab'}
- d) L = {a, b}*

**9.2** Qual problema é decidível?
- a) L(M) é vazia? (para MT M)
- b) L(M) = Σ*? (para MT M)
- c) L(G) é vazia? (para GLC G)
- d) M para em w? (para MT M e string w)

**9.3** CYK tem complexidade:
- a) O(n)
- b) O(n²)
- c) O(n³)
- d) O(2^n)

**9.4** Qual NÃO é fechamento para linguagens regulares?
- a) União
- b) Complemento
- c) Interseção com LLC
- d) Concatenação

**9.5** Tese de Church-Turing afirma que:
- a) P = NP
- b) Todo algoritmo pode ser implementado em MT
- c) Problema da Parada é decidível
- d) Computação quântica é mais poderosa

---

### 10. Questões Dissertativas

**10.1** Compare AFDs e APs em termos de:
- Poder computacional
- Aplicações práticas
- Complexidade de algoritmos

**10.2** Explique o papel de GLCs em compiladores e suas limitações.

**10.3** Discuta: "Nem todo problema computável é eficientemente computável."

**10.4** Como a teoria de autômatos impacta o desenvolvimento de software moderno?

---

## Gabarito Resumido

### Parte 1.1
a) `\b(if|else|while|for|return)\b`
b) `[a-zA-Z_][a-zA-Z0-9_]*`
c) `\d+`

### Parte 4.3
a) Use p = comprimento de pumping, string s = 0^p 1^p
b) Use s = ww onde |w| = p
c) Use propriedades de números primos

### Parte 6.3
a) Indecidível (Teorema de Rice - propriedade da linguagem)
b) Decidível (propriedade da descrição)
c) Indecidível (Teorema de Rice)
d) Decidível (propriedade da descrição para inputs limitados)

### Múltipla Escolha
9.1: b | 9.2: c | 9.3: c | 9.4: c | 9.5: b

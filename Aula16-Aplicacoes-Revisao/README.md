# Aula 16 - Aplicações e Revisão

## Tema: Aplicações em Compiladores e Revisão Geral

### Objetivos da Aula
- Aplicar conceitos de linguagens formais em compiladores
- Conectar teoria com prática
- Revisar todos os conceitos da disciplina
- Preparar para avaliação final

---

## 1. Aplicações em Compiladores

### 1.1 Arquitetura de um Compilador

```
Código Fonte
    ↓
┌─────────────────┐
│ Análise Léxica  │ ← Autômatos Finitos / Expressões Regulares
│   (Scanner)     │
└─────────────────┘
    ↓ (tokens)
┌─────────────────┐
│ Análise Sintática│ ← Gramáticas Livres de Contexto / Autômatos de Pilha
│    (Parser)      │
└─────────────────┘
    ↓ (árvore)
┌─────────────────┐
│Análise Semântica│ ← Gramáticas Sensíveis ao Contexto (limitado)
└─────────────────┘
    ↓
┌─────────────────┐
│Geração de Código│
└─────────────────┘
    ↓
Código Objeto
```

---

### 1.2 Análise Léxica (Tokenização)

**Objetivo**: Dividir código em tokens (palavras-chave, identificadores, números, etc.)

**Ferramentas**: Expressões Regulares e Autômatos Finitos

#### Exemplo: Tokens de uma Linguagem

```python
# Padrões de tokens (expressões regulares)
tokens = {
    'PALAVRA_CHAVE': r'\b(if|else|while|for|return)\b',
    'IDENTIFICADOR': r'[a-zA-Z_][a-zA-Z0-9_]*',
    'NUMERO': r'\d+(\.\d+)?',
    'OPERADOR': r'[+\-*/=<>!]+',
    'DELIMITADOR': r'[;,(){}[\]]',
    'ESPACOS': r'\s+',
}
```

#### Implementação: AFD para Reconhecimento de Números

```
Estados: {q0, q1, q2, q3}
q0: estado inicial
q1: leu dígitos inteiros
q2: leu ponto decimal
q3: leu parte fracionária (FINAL)

Transições:
  q0 --[0-9]--> q1
  q1 --[0-9]--> q1
  q1 --[.]--> q2
  q2 --[0-9]--> q3
  q3 --[0-9]--> q3
```

**Aplicação Real**: 
- Lex/Flex (geradores de analisadores léxicos)
- Convertem expressões regulares em AFDs otimizados

---

### 1.3 Análise Sintática (Parsing)

**Objetivo**: Verificar se sequência de tokens forma programa válido

**Ferramentas**: Gramáticas Livres de Contexto

#### Exemplo: Gramática de Expressões Aritméticas

```
E → E + T | E - T | T
T → T * F | T / F | F
F → (E) | num | id
```

**Características**:
- Livre de contexto
- Define precedência de operadores
- Define associatividade

#### Métodos de Parsing

**1. Top-Down (LL)**:
- Começa do símbolo inicial
- Tenta derivar a string de entrada
- Exemplos: Recursive Descent, LL(1)

**2. Bottom-Up (LR)**:
- Começa da string de entrada
- Tenta reduzir até o símbolo inicial
- Exemplos: LR(0), SLR, LALR, LR(1)
- Mais poderoso que LL

**Ferramentas Reais**:
- YACC/Bison (geradores de parsers LR)
- ANTLR (LL(*) - more powerful LL)

#### Exemplo: Parser Recursivo Descendente

```python
class Parser:
    def parse_expression(self):
        """E → T (('+' | '-') T)*"""
        result = self.parse_term()
        while self.current_token in ['+', '-']:
            op = self.current_token
            self.advance()
            right = self.parse_term()
            result = BinaryOp(op, result, right)
        return result
    
    def parse_term(self):
        """T → F (('*' | '/') F)*"""
        result = self.parse_factor()
        while self.current_token in ['*', '/']:
            op = self.current_token
            self.advance()
            right = self.parse_factor()
            result = BinaryOp(op, result, right)
        return result
    
    def parse_factor(self):
        """F → num | id | '(' E ')'"""
        if self.current_token.type == 'NUMBER':
            value = self.current_token.value
            self.advance()
            return Number(value)
        elif self.current_token.type == 'ID':
            name = self.current_token.value
            self.advance()
            return Variable(name)
        elif self.current_token == '(':
            self.advance()
            result = self.parse_expression()
            self.expect(')')
            return result
```

---

### 1.4 Análise Semântica

**Objetivo**: Verificar correção de tipos, escopo de variáveis, etc.

**Limitação**: GLCs não conseguem expressar tudo!

**Exemplos de regras NÃO expressáveis em GLC**:
- Variável deve ser declarada antes de usar
- Tipos em expressões devem ser compatíveis
- Número de parâmetros em chamada de função

**Solução**: Análise semântica separada (não é parsing)

#### Tabela de Símbolos

```python
class SymbolTable:
    def __init__(self):
        self.scopes = [{}]  # pilha de escopos
    
    def define(self, name, type_info):
        """Define variável no escopo atual"""
        self.scopes[-1][name] = type_info
    
    def lookup(self, name):
        """Busca variável em todos os escopos"""
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        raise NameError(f"Variável '{name}' não declarada")
    
    def enter_scope(self):
        """Entra em novo escopo (bloco, função)"""
        self.scopes.append({})
    
    def exit_scope(self):
        """Sai do escopo atual"""
        self.scopes.pop()
```

---

### 1.5 Outras Aplicações

#### Expressões Regulares em Editores

- **Find/Replace**: VSCode, vim, grep
- **Validação**: Email, URLs, números de telefone
- **Syntax Highlighting**: Reconhecimento de padrões de código

#### Validação de Entrada

```python
import re

# Valida email (simplificado)
email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# Valida CPF
cpf_pattern = r'^\d{3}\.\d{3}\.\d{3}-\d{2}$'

# Valida data (DD/MM/AAAA)
date_pattern = r'^\d{2}/\d{2}/\d{4}$'
```

#### Processamento de Texto

- **Tokenização NLP**: Dividir texto em palavras/sentenças
- **Extração de Informações**: Encontrar padrões em documentos
- **Web Scraping**: Extrair dados de HTML

---

## 2. Revisão Geral da Disciplina

### 2.1 Hierarquia de Chomsky

| Tipo | Nome | Gramática | Autômato | Exemplo |
|------|------|-----------|----------|---------|
| 3 | Regular | A → aB \| a | AFD, AFN | a*b* |
| 2 | Livre de Contexto | A → α | AP | a^n b^n |
| 1 | Sensível ao Contexto | αAβ → αγβ | ASC | a^n b^n c^n |
| 0 | Irrestrita | α → β | MT | Qualquer |

### 2.2 Propriedades de Fechamento

|                    | Regular | Livre Contexto | Decidível |
|--------------------|---------|----------------|-----------|
| União              | ✓       | ✓              | ✓         |
| Concatenação       | ✓       | ✓              | ✓         |
| Estrela de Kleene  | ✓       | ✓              | ✓         |
| Interseção         | ✓       | ✗              | ✓         |
| Complemento        | ✓       | ✗              | ✓         |

### 2.3 Problemas de Decisão

#### Para Linguagens Regulares (AFD):

| Problema | Decidível? | Algoritmo |
|----------|------------|-----------|
| Aceitação | ✓ | Simular AFD |
| Vazio | ✓ | BFS para estados finais |
| Finitude | ✓ | Detectar ciclos em caminhos úteis |
| Equivalência | ✓ | Produto cartesiano + vazio |

#### Para Linguagens Livres de Contexto (GLC):

| Problema | Decidível? | Algoritmo |
|----------|------------|-----------|
| Aceitação | ✓ | CYK |
| Vazio | ✓ | Verificar variáveis úteis |
| Finitude | ✓ | Variáveis auto-deriváveis |
| Equivalência | ✗ | Indecidível |
| Ambiguidade | ✗ | Indecidível |

#### Para Máquinas de Turing:

| Problema | Decidível? | Reconhecível? |
|----------|------------|---------------|
| A_TM | ✗ | ✓ |
| Complemento A_TM | ✗ | ✗ |
| HALT_TM | ✗ | ✓ |
| E_TM | ✗ | ✗ |
| EQ_TM | ✗ | ✗ |

---

### 2.4 Conversões e Algoritmos Importantes

#### Conversões entre Autômatos

```
AFN → AFD (Construção de Subconjuntos)
AFN-ε → AFN (Fecho-ε)
ER → AFN (Construção de Thompson)
AFD → ER (Eliminação de Estados)
GLC → FNC (Forma Normal de Chomsky)
GLC → FNG (Forma Normal de Greibach)
```

#### Algoritmos de Parsing

```
CYK: O(n³) para GLCs em FNC
Earley: O(n³) geral, O(n) para GLCs não ambíguas
LL(k): Linear para GLCs LL(k)
LR(k): Linear para GLCs LR(k)
```

#### Minimização

```
AFD: Algoritmo de Minimização (Hopcroft)
GLC: Eliminação de símbolos inúteis, produções-ε, produções unitárias
```

---

### 2.5 Conceitos-Chave

#### Linguagens Regulares
- **Pumping Lemma**: Prova que linguagem NÃO é regular
- **Fechamento**: União, interseção, complemento, concatenação, estrela
- **Aplicações**: Análise léxica, expressões regulares

#### Linguagens Livres de Contexto
- **Pumping Lemma para GLC**: Prova que linguagem NÃO é LLC
- **Ambiguidade**: Múltiplas árvores de derivação
- **Aplicações**: Análise sintática

#### Máquinas de Turing
- **Tese de Church-Turing**: Define computabilidade
- **Indecidibilidade**: Problema da Parada
- **Redução**: Técnica para provar indecidibilidade

---

## 3. Exercícios de Revisão

### 3.1 Autômatos e Expressões Regulares

**1.** Construa AFD para L = {w | w contém "abc" como substring}

**2.** Converta a ER `(a|b)*abb` para AFN

**3.** Prove que L = {a^n b^n | n ≥ 0} não é regular usando Pumping Lemma

---

### 3.2 Gramáticas Livres de Contexto

**4.** Escreva GLC para L = {w w^R | w ∈ {a,b}*} (palíndromos)

**5.** Converta a gramática abaixo para FNC:
```
S → AB | a
A → aA | ε
B → bB | b
```

**6.** Use CYK para verificar se "aabb" ∈ L(G):
```
S → AB | SS
A → a
B → b
```

---

### 3.3 Decidibilidade

**7.** Prove que INFINITE_TM = {⟨M⟩ | L(M) é infinita} é indecidível

**8.** Classifique as propriedades como decidíveis ou indecidíveis:
- a) M tem 10 estados
- b) L(M) é vazia
- c) M usa o símbolo 'a' em alguma transição
- d) L(M) é regular

---

### 3.4 Aplicações em Compiladores

**9.** Escreva expressões regulares para:
- a) Identificadores (começam com letra, podem ter letras/dígitos)
- b) Números de ponto flutuante
- c) Comentários de linha (// ...)

**10.** Desenhe árvore de derivação para `2 + 3 * 4` usando a gramática:
```
E → E + T | T
T → T * F | F
F → num
```

---

## 4. Tópicos Avançados (Opcional)

### 4.1 Análise Sintática Avançada
- GLR Parsing (Generalized LR)
- PEG (Parsing Expression Grammars)
- Parser Combinators

### 4.2 Otimizações de Compiladores
- Análise de fluxo de dados
- Otimização de código
- Geração de código eficiente

### 4.3 Linguagens Além de Livres de Contexto
- Attribute Grammars
- Two-Level Grammars
- Linguagens Dependentes de Contexto

### 4.4 Tópicos de Teoria
- Complexidade Computacional (P, NP, NP-Completo)
- Lógica Computacional
- Teoria dos Tipos

---

## 5. Recursos para Estudo

### Livros Recomendados
1. **Sipser, M.** "Introduction to the Theory of Computation"
2. **Hopcroft, J. E., et al.** "Introduction to Automata Theory, Languages, and Computation"
3. **Aho, A. V., et al.** "Compilers: Principles, Techniques, and Tools" (Dragon Book)

### Ferramentas Online
- **Automaton Simulator**: JFLAP
- **Regex Testers**: regex101.com, regexr.com
- **Parser Generators**: ANTLR, Bison/Flex

### Prática
- LeetCode (problemas de regex, parsing)
- HackerRank (teoria da computação)
- Implementar mini-compilador

---

## 6. Checklist Final

### ✓ Você deve ser capaz de:

**Linguagens Regulares**:
- [ ] Construir AFD/AFN para linguagem dada
- [ ] Converter entre ER, AFN, AFD
- [ ] Minimizar AFD
- [ ] Aplicar Pumping Lemma
- [ ] Usar expressões regulares

**Linguagens Livres de Contexto**:
- [ ] Escrever gramáticas para linguagens
- [ ] Converter para FNC/FNG
- [ ] Usar algoritmo CYK
- [ ] Identificar ambiguidade
- [ ] Aplicar Pumping Lemma para GLC

**Máquinas de Turing**:
- [ ] Desenhar MT para linguagem
- [ ] Entender Tese de Church-Turing
- [ ] Provar indecidibilidade por redução
- [ ] Aplicar Teorema de Rice

**Compiladores**:
- [ ] Entender fases de compilação
- [ ] Escrever analisador léxico
- [ ] Implementar parser
- [ ] Usar tabela de símbolos

---

## 7. Simulado

### Questão 1 (2.0 pontos)
Construa um AFD que aceite strings binárias divisíveis por 3.

### Questão 2 (2.0 pontos)
Prove que L = {a^i b^j c^k | i = j ou j = k} não é livre de contexto.

### Questão 3 (2.0 pontos)
Escreva uma gramática livre de contexto para expressões aritméticas com +, -, *, / e parênteses, respeitando precedência de operadores.

### Questão 4 (2.0 pontos)
Prove que o problema "L(M) contém pelo menos uma string palíndroma" é indecidível para Máquinas de Turing.

### Questão 5 (2.0 pontos)
Implemente em pseudocódigo um analisador léxico que reconheça identificadores, números e operadores aritméticos.

---

## Conclusão

Parabéns por completar a disciplina de Linguagens Formais e Autômatos!

**Conceitos principais**:
1. Hierarquia de linguagens (Regular → LLC → Decidível → Reconhecível)
2. Relação entre gramáticas e autômatos
3. Limites da computação (indecidibilidade)
4. Aplicações práticas (compiladores, regex, parsing)

**Continue estudando**:
- Teoria da Complexidade (P vs NP)
- Compiladores avançados
- Linguagens de Programação
- Inteligência Artificial

Boa sorte! 🎓

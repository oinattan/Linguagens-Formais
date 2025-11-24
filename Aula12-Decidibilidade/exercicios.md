# Exercícios - Aula 12: Decidibilidade

## Exercícios Teóricos

### 1. Conceitos Básicos
**a)** Explique a diferença entre uma linguagem decidível e uma linguagem reconhecível.

**b)** Dê um exemplo de uma linguagem que é reconhecível mas não decidível.

**c)** Toda linguagem decidível é reconhecível? Justifique.

---

### 2. Autômatos Finitos
**a)** Prove formalmente que o problema da aceitação para AFDs é decidível.

**b)** Dado o AFD abaixo, determine se a linguagem aceita é:
   - Vazia
   - Finita
   - Infinita

```
Estados: {q0, q1, q2}
Alfabeto: {a, b}
Estado inicial: q0
Estados finais: {q2}
Transições:
  δ(q0, a) = q1
  δ(q0, b) = q0
  δ(q1, a) = q2
  δ(q1, b) = q0
  δ(q2, a) = q2
  δ(q2, b) = q2
```

**c)** Descreva um algoritmo para verificar se dois AFDs são equivalentes.

---

### 3. Gramáticas Livres de Contexto
**a)** Aplique o algoritmo CYK para verificar se a string "aabb" pertence à linguagem gerada pela gramática:
```
S → AB | SS
A → a
B → b
```

**b)** Determine se a linguagem gerada pela gramática abaixo é vazia:
```
S → AB
A → aA | ε
B → bB
```

**c)** Prove que o problema do vazio para GLCs é decidível.

---

## Exercícios Práticos

### 4. Implementação - AFD
Implemente em Python uma função que recebe um AFD e uma string e determina se a string é aceita.

```python
def simula_afd(afd, string):
    """
    afd: dicionário com as chaves:
         - 'estados': conjunto de estados
         - 'alfabeto': conjunto de símbolos
         - 'transicoes': dict de (estado, simbolo) -> estado
         - 'inicial': estado inicial
         - 'finais': conjunto de estados finais
    string: string de entrada
    
    Retorna: True se aceita, False caso contrário
    """
    # Seu código aqui
    pass
```

---

### 5. Implementação - Problema do Vazio
Implemente uma função que determina se a linguagem aceita por um AFD é vazia.

```python
def linguagem_vazia(afd):
    """
    Retorna True se L(afd) = ∅, False caso contrário
    """
    # Seu código aqui
    pass
```

---

### 6. Implementação - Problema da Finitude
Implemente uma função que determina se a linguagem aceita por um AFD é finita.

```python
def linguagem_finita(afd):
    """
    Retorna True se L(afd) é finita, False caso contrário
    """
    # Seu código aqui
    pass
```

---

### 7. Implementação - Algoritmo CYK
Implemente o algoritmo CYK para verificar se uma string pertence a uma GLC em FNC.

```python
def cyk(gramatica, string):
    """
    gramatica: GLC em Forma Normal de Chomsky
    string: string de entrada
    
    Retorna: True se string ∈ L(gramatica), False caso contrário
    """
    # Seu código aqui
    pass
```

---

## Exercícios Avançados

### 8. Complexidade
**a)** Qual a complexidade de tempo do algoritmo de decisão para aceitação em AFDs?

**b)** Qual a complexidade do algoritmo CYK?

**c)** Compare a eficiência de decisão entre AFDs e GLCs.

---

### 9. Propriedades de Fechamento
Prove que a classe de linguagens decidíveis é fechada sob:

**a)** União

**b)** Interseção

**c)** Complemento

**d)** Concatenação

---

### 10. Desafio
Considere o seguinte problema:
"Dados dois AFDs M1 e M2, existe alguma string aceita por M1 mas não por M2?"

**a)** Este problema é decidível? Justifique.

**b)** Se sim, descreva um algoritmo para resolvê-lo.

**c)** Qual a complexidade do seu algoritmo?

---

## Respostas e Dicas

### Dica para Exercício 2b
Use busca em largura a partir do estado inicial para verificar quais estados finais são alcançáveis.

### Dica para Exercício 3a
Construa a tabela CYK de baixo para cima, começando com substrings de tamanho 1.

### Dica para Exercício 6
Verifique se existe algum ciclo em um caminho do estado inicial a um estado final. Use o princípio: se existe string aceita com comprimento entre n e 2n-1 (onde n é o número de estados), a linguagem é infinita.

### Dica para Exercício 10
Pense em termos de diferença de linguagens: L(M1) - L(M2) ≠ ∅?

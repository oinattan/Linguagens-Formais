# Aula 12 - Decidibilidade e Indecidibilidade

## Tema: Problemas Decidíveis

### Objetivos da Aula
- Compreender o conceito de decidibilidade em linguagens formais
- Identificar problemas decidíveis e suas características
- Estudar algoritmos de decisão para autômatos finitos e gramáticas

---

## 1. Conceitos Fundamentais

### 1.1 Decidibilidade
Uma linguagem é **decidível** se existe uma Máquina de Turing que:
- Para em todos os inputs
- Aceita strings que pertencem à linguagem
- Rejeita strings que não pertencem à linguagem

### 1.2 Diferença entre Decidível e Reconhecível
- **Decidível**: A MT sempre para (aceita ou rejeita)
- **Reconhecível**: A MT pode não parar para algumas entradas

---

## 2. Problemas Decidíveis em Autômatos Finitos

### 2.1 Problema da Aceitação
**Problema**: Dado um AFD M e uma string w, M aceita w?
- **Resposta**: Decidível
- **Algoritmo**: Simular M em w

### 2.2 Problema do Vazio
**Problema**: Dado um AFD M, L(M) é vazio?
- **Resposta**: Decidível
- **Algoritmo**: Busca em largura/profundidade para encontrar estados finais alcançáveis

### 2.3 Problema da Finitude
**Problema**: Dado um AFD M, L(M) é finita?
- **Resposta**: Decidível
- **Algoritmo**: Verificar se existe ciclo em caminho do estado inicial a estado final

### 2.4 Problema da Equivalência
**Problema**: Dados dois AFDs M1 e M2, L(M1) = L(M2)?
- **Resposta**: Decidível
- **Algoritmo**: Verificar se L(M1) △ L(M2) = ∅ (diferença simétrica)

---

## 3. Problemas Decidíveis em Gramáticas Livres de Contexto

### 3.1 Problema da Aceitação
**Problema**: Dada uma GLC G e uma string w, w ∈ L(G)?
- **Resposta**: Decidível
- **Algoritmo**: Algoritmo CYK (Cocke-Younger-Kasami)

### 3.2 Problema do Vazio
**Problema**: Dada uma GLC G, L(G) é vazio?
- **Resposta**: Decidível
- **Algoritmo**: Verificar se símbolo inicial é útil

### 3.3 Problema da Finitude
**Problema**: Dada uma GLC G, L(G) é finita?
- **Resposta**: Decidível
- **Algoritmo**: Converter para FNC e verificar variáveis auto-deriváveis

---

## 4. Exemplos Práticos

### Exemplo 1: Verificando Aceitação em AFD
```
AFD M = ({q0, q1}, {0, 1}, δ, q0, {q1})
δ(q0, 0) = q0
δ(q0, 1) = q1
δ(q1, 0) = q0
δ(q1, 1) = q1

String w = "101"
Simulação: q0 →1 q1 →0 q0 →1 q1 ✓ (aceita)
```

### Exemplo 2: Algoritmo CYK para GLC
```
Gramática G em FNC:
S → AB | a
A → a
B → b

String w = "ab"
Tabela CYK demonstra que w ∈ L(G)
```

---

## 5. Teoremas Importantes

### Teorema 1
Toda linguagem regular é decidível.

### Teorema 2
Toda linguagem livre de contexto é decidível.

### Teorema 3
A classe de linguagens decidíveis é fechada sob:
- União
- Concatenação
- Complemento
- Interseção

---

## 6. Exercícios

### Exercício 1
Prove que o problema da aceitação para AFNs é decidível.

### Exercício 2
Descreva um algoritmo para determinar se um AFD aceita pelo menos uma string.

### Exercício 3
Dado um AFD com n estados, qual o tamanho máximo da menor string aceita?

### Exercício 4
Implemente o algoritmo CYK para verificar se uma string pertence a uma GLC.

---

## 7. Referências
- Sipser, M. "Introduction to the Theory of Computation"
- Hopcroft, J. E., Motwani, R., Ullman, J. D. "Introduction to Automata Theory, Languages, and Computation"

---

## Próxima Aula
Aula 14: Problemas Indecidíveis e Redução

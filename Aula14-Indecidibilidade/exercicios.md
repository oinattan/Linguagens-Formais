# Exercícios - Aula 14: Indecidibilidade e Redução

## Exercícios Teóricos

### 1. Conceitos Fundamentais

**a)** Explique a diferença entre:
   - Linguagem indecidível
   - Linguagem não reconhecível

**b)** Dê exemplos de:
   - Uma linguagem decidível
   - Uma linguagem indecidível mas reconhecível
   - Uma linguagem não reconhecível

**c)** Se uma linguagem A é indecidível, o que podemos afirmar sobre seu complemento Ā?

---

### 2. Problema da Parada

**a)** Explique com suas palavras por que o Problema da Parada é indecidível.

**b)** Considere a seguinte "prova" incorreta:
```
"Podemos decidir A_TM simplesmente simulando M em w:
 - Se M aceita, aceitamos
 - Se M rejeita, rejeitamos"
```
Por que essa "prova" está errada?

**c)** Prove que o seguinte problema é indecidível:
```
HALT_TM = {⟨M, w⟩ | M para quando executada com input w}
```

---

### 3. Redução

**a)** Defina formalmente o que significa A ≤_m B (A é redutível a B).

**b)** Prove que se A ≤_m B e B é decidível, então A é decidível.

**c)** Prove que se A ≤_m B e A é indecidível, então B é indecidível.

**d)** Mostre que a relação ≤_m é transitiva: se A ≤_m B e B ≤_m C, então A ≤_m C.

---

### 4. Provas de Indecidibilidade por Redução

**Exercício 4.1**: Prove que E_TM é indecidível.
```
E_TM = {⟨M⟩ | L(M) = ∅}
```
**Dica**: Reduza A_TM a E_TM. Construa M' que tem linguagem vazia se e somente se M não aceita w.

---

**Exercício 4.2**: Prove que REGULAR_TM é indecidível.
```
REGULAR_TM = {⟨M⟩ | L(M) é regular}
```
**Dica**: Reduza A_TM a REGULAR_TM. Construa M' cuja linguagem é regular se e somente se M aceita w.

---

**Exercício 4.3**: Prove que EQ_TM é indecidível.
```
EQ_TM = {⟨M1, M2⟩ | L(M1) = L(M2)}
```
**Dica**: Reduza E_TM a EQ_TM.

---

**Exercício 4.4**: Prove que ALL_TM é indecidível.
```
ALL_TM = {⟨M⟩ | L(M) = Σ*}
```

---

**Exercício 4.5**: Prove que o seguinte problema é indecidível:
```
INFINITE_TM = {⟨M⟩ | L(M) é infinita}
```

---

### 5. Teorema de Rice

**a)** Enuncie o Teorema de Rice.

**b)** Para cada propriedade abaixo, determine se é decidível usando o Teorema de Rice:
   - i) L(M) contém a string "abc"
   - ii) M tem menos de 100 estados
   - iii) L(M) é livre de contexto
   - iv) M aceita pelo menos uma string
   - v) M sempre para em menos de 100 passos
   - vi) A descrição de M tem menos de 1KB

**c)** Explique por que o Teorema de Rice não se aplica às propriedades ii), v) e vi).

---

### 6. Problema da Correspondência de Post

**a)** Defina o Problema da Correspondência de Post (PCP).

**b)** Determine se os seguintes conjuntos de dominós têm solução:

**Exemplo 1**:
```
{(b, bbb), (babbb, ba), (ba, a)}
```

**Exemplo 2**:
```
{(ab, aba), (bab, b), (a, a)}
```

**c)** Por que o PCP é importante na teoria da computação?

---

### 7. Complemento e Reconhecibilidade

**a)** Prove que se A e Ā são ambos reconhecíveis, então A é decidível.

**b)** Use o resultado anterior para mostrar que o complemento de A_TM não é reconhecível.

**c)** Dê um exemplo de uma linguagem que não é reconhecível.

---

## Exercícios Práticos

### 8. Simulação de Redução

Implemente em Python um simulador que demonstra a redução de A_TM para E_TM.

```python
def construtor_M_linha(M, w):
    """
    Constrói M' que tem linguagem vazia se e somente se M não aceita w
    
    M': Para input x:
        1. Se x != w, rejeita
        2. Se x == w, simula M em w
        3. Aceita se M aceita
    
    Retorna: Descrição de M'
    """
    # Seu código aqui
    pass

def reducao_ATM_para_ETM(M, w):
    """
    Simula a redução de A_TM para E_TM
    
    Se tivéssemos um decisor para E_TM (chamado R),
    poderíamos decidir A_TM da seguinte forma:
    
    1. Construir M' usando construtor_M_linha(M, w)
    2. Executar R em M'
    3. Se R diz que L(M') = ∅, M não aceita w
    4. Se R diz que L(M') ≠ ∅, M aceita w
    """
    # Seu código aqui
    pass
```

---

### 9. Verificador de Propriedades

Implemente funções que verificam propriedades **decidíveis** de MTs:

```python
class MT:
    def __init__(self, estados, alfabeto_entrada, alfabeto_fita, 
                 transicoes, inicial, finais):
        self.estados = estados
        self.alfabeto_entrada = alfabeto_entrada
        self.alfabeto_fita = alfabeto_fita
        self.transicoes = transicoes
        self.inicial = inicial
        self.finais = finais

def tem_n_estados(M, n):
    """Verifica se M tem exatamente n estados"""
    # Seu código aqui
    pass

def tem_transicao(M, origem, simbolo, destino):
    """Verifica se existe transição específica"""
    # Seu código aqui
    pass

def usa_simbolo(M, simbolo):
    """Verifica se M usa determinado símbolo do alfabeto"""
    # Seu código aqui
    pass
```

---

### 10. Análise de PCP

Implemente um verificador para o Problema da Correspondência de Post:

```python
def verifica_solucao_pcp(pares, indices):
    """
    Verifica se uma sequência de índices é solução para PCP
    
    pares: lista de tuplas (top, bottom)
    indices: lista de índices (1-indexed)
    
    Retorna: True se é solução válida
    """
    # Seu código aqui
    pass

def busca_solucao_pcp(pares, max_length=10):
    """
    Busca solução para PCP com força bruta
    (limitada a sequências de tamanho max_length)
    
    ATENÇÃO: Esta função NÃO decide PCP!
    Ela apenas busca soluções até certo tamanho.
    """
    # Seu código aqui
    pass
```

---

## Exercícios Avançados

### 11. Hierarquia de Problemas

Complete a tabela indicando se cada linguagem é decidível, reconhecível ou não reconhecível:

| Linguagem | Descrição | Decidível? | Reconhecível? |
|-----------|-----------|------------|---------------|
| A_DFA | {⟨M, w⟩ \| DFA M aceita w} | ? | ? |
| A_CFG | {⟨G, w⟩ \| CFG G gera w} | ? | ? |
| A_TM | {⟨M, w⟩ \| MT M aceita w} | ? | ? |
| Ā_TM | Complemento de A_TM | ? | ? |
| E_TM | {⟨M⟩ \| L(M) = ∅} | ? | ? |
| EQ_TM | {⟨M1, M2⟩ \| L(M1) = L(M2)} | ? | ? |

---

### 12. Prova Original

Prove que o seguinte problema é indecidível:

```
STATE_ENTRY_TM = {⟨M, q⟩ | MT M entra no estado q para algum input}
```

**Dica**: Reduza A_TM a STATE_ENTRY_TM.

---

### 13. Teorema de Rice - Aplicação

Use o Teorema de Rice para determinar se os seguintes problemas são decidíveis:

**a)** {⟨M⟩ | L(M) contém todas as strings de tamanho par}

**b)** {⟨M⟩ | M aceita a string vazia ε}

**c)** {⟨M⟩ | M tem um ciclo em sua descrição}

**d)** {⟨M⟩ | L(M) ⊆ L(M')} para alguma M' fixa

---

### 14. Desafio - Múltiplas Reduções

Demonstre a cadeia de reduções:
```
A_TM ≤_m HALT_TM ≤_m E_TM ≤_m REGULAR_TM ≤_m EQ_TM
```

Para cada redução, descreva detalhadamente a função de redução.

---

## Respostas e Dicas

### Dica para Exercício 4.1
Construa M' que:
- Ignora seu input
- Simula M em w
- Aceita se M aceita

Assim: M aceita w ⟺ L(M') ≠ ∅

### Dica para Exercício 4.2
Construa M' que aceita:
- Strings da forma 0^n 1^n se M aceita w
- Todas as strings se M não aceita w

### Dica para Exercício 7.a
Se A e Ā são reconhecíveis, construa decisor que simula ambos reconhecedores em paralelo.

### Dica para Exercício 12
Construa M' que:
- Simula M em w
- Entra no estado q se e somente se M aceita w

# Aula 14 - Decidibilidade e Indecidibilidade

## Tema: Problemas Decidíveis, Indecidíveis e Redução

### Objetivos da Aula
- Compreender problemas indecidíveis e suas implicações
- Estudar o Problema da Parada (Halting Problem)
- Aprender técnicas de redução para provar indecidibilidade
- Explorar outros problemas indecidíveis importantes

---

## 1. Introdução à Indecidibilidade

### 1.1 O que é Indecidibilidade?
Uma linguagem é **indecidível** se não existe Máquina de Turing que:
- Sempre para (para todo input)
- Decide corretamente se w ∈ L

**Importante**: Indecidível ≠ Não reconhecível
- Indecidível: pode ser reconhecível, mas não decidível
- Não reconhecível: nem sequer existe MT que a reconheça

### 1.2 Hierarquia de Linguagens
```
Todas as Linguagens
    │
    ├── Reconhecíveis (Recursivamente Enumeráveis)
    │   │
    │   ├── Decidíveis (Recursivas)
    │   │   │
    │   │   ├── Livres de Contexto
    │   │   │   │
    │   │   │   └── Regulares
    │   │   │
    │   │   └── Não Livres de Contexto (ex: a^n b^n c^n)
    │   │
    │   └── Reconhecíveis mas Indecidíveis (ex: A_TM)
    │
    └── Não Reconhecíveis (ex: complemento de A_TM)
```

---

## 2. O Problema da Parada (Halting Problem)

### 2.1 Definição
**A_TM**: Problema da Aceitação para Máquinas de Turing
- Input: ⟨M, w⟩ onde M é uma MT e w é uma string
- Questão: M aceita w?

**Teorema**: A_TM é reconhecível mas **indecidível**.

### 2.2 Prova de Indecidibilidade (por Contradição)

**Prova por Diagonalização**:

Suponha que existe uma MT H que decide A_TM:
```
H(⟨M, w⟩) = {
    aceita, se M aceita w
    rejeita, se M não aceita w
}
```

Construímos D usando H:
```
D(⟨M⟩) = {
    aceita, se H rejeita ⟨M, ⟨M⟩⟩
    rejeita, se H aceita ⟨M, ⟨M⟩⟩
}
```

Pergunta: O que acontece com D(⟨D⟩)?
- Se D aceita ⟨D⟩ → H rejeita ⟨D, ⟨D⟩⟩ → D rejeita ⟨D⟩ **CONTRADIÇÃO**
- Se D rejeita ⟨D⟩ → H aceita ⟨D, ⟨D⟩⟩ → D aceita ⟨D⟩ **CONTRADIÇÃO**

**Conclusão**: H não pode existir, logo A_TM é indecidível.

### 2.3 Variantes do Problema da Parada

**HALT_TM**: M para em w?
- **Indecidível**

**E_TM**: L(M) = ∅?
- **Indecidível**

**REGULAR_TM**: L(M) é regular?
- **Indecidível**

**EQ_TM**: L(M1) = L(M2)?
- **Indecidível**

---

## 3. Técnicas de Redução

### 3.1 Redução de Turing (Mapping Reduction)

**Definição**: Linguagem A é **redutível** a linguagem B (A ≤_m B) se existe função computável f tal que:
```
w ∈ A ⟺ f(w) ∈ B
```

**Propriedades**:
- Se A ≤_m B e B é decidível → A é decidível
- Se A ≤_m B e A é indecidível → B é indecidível
- Se A ≤_m B e B é reconhecível → A é reconhecível

### 3.2 Como Provar Indecidibilidade por Redução

**Passos**:
1. Escolha um problema conhecido como indecidível (ex: A_TM)
2. Assuma que o novo problema P é decidível
3. Mostre que isso implica que A_TM seria decidível
4. Contradição → P é indecidível

### 3.3 Exemplo: E_TM é Indecidível

**Teorema**: E_TM = {⟨M⟩ | L(M) = ∅} é indecidível

**Prova**: Redução de A_TM para E_TM

Suponha que E_TM é decidível por uma MT R.
Construímos S para decidir A_TM:

```
S(⟨M, w⟩):
    1. Construa M' que:
       - Em input x:
       - Se x ≠ w, rejeita
       - Se x = w, simula M em w e aceita se M aceita
    2. Execute R em ⟨M'⟩
    3. Se R aceita (L(M') = ∅), rejeita
    4. Se R rejeita (L(M') ≠ ∅), aceita
```

**Análise**:
- Se M aceita w → L(M') = {w} → R rejeita → S aceita ✓
- Se M não aceita w → L(M') = ∅ → R aceita → S rejeita ✓

Logo S decide A_TM, **contradição**!

---

## 4. Teorema de Rice

### 4.1 Enunciado

**Teorema de Rice**: Toda propriedade não trivial sobre linguagens reconhecíveis por MTs é indecidível.

**Propriedade não trivial**: 
- Existe MT M1 que satisfaz a propriedade
- Existe MT M2 que não satisfaz a propriedade

### 4.2 Aplicações

Propriedades **indecidíveis** (pelo Teorema de Rice):
- L(M) é regular?
- L(M) é livre de contexto?
- L(M) é finita?
- L(M) contém a string "abc"?
- L(M) = Σ*?

Propriedades **decidíveis** (não são sobre a linguagem):
- M tem 5 estados?
- M tem uma transição de q0 para q1 com símbolo 'a'?

---

## 5. Outros Problemas Indecidíveis

### 5.1 Problema da Correspondência de Post (PCP)

**Input**: Conjunto de pares de strings {(t1, b1), (t2, b2), ..., (tn, bn)}

**Questão**: Existe sequência de índices i1, i2, ..., ik tal que:
```
t_i1 t_i2 ... t_ik = b_i1 b_i2 ... b_ik
```

**Resultado**: **Indecidível**

**Exemplo**:
```
Pares: {(ab, a), (a, ba), (ba, b)}
Solução: índices 2, 1, 3
  Top: a + ab + ba = aabba
  Bot: ba + a + b = baab (não funciona)
```

### 5.2 10º Problema de Hilbert

**Questão**: Dada equação diofantina (polinômio com coeficientes inteiros), existe solução inteira?

**Resultado**: **Indecidível** (provado por Matiyasevich em 1970)

### 5.3 Problemas sobre Gramáticas

**Ambiguidade de GLCs**:
- Input: GLC G
- Questão: G é ambígua?
- **Resultado**: **Indecidível**

**Interseção de GLCs**:
- Input: GLCs G1 e G2
- Questão: L(G1) ∩ L(G2) = ∅?
- **Resultado**: **Indecidível**

---

## 6. Linguagens Não Reconhecíveis

### 6.1 Complemento de A_TM

**Teorema**: Se A e Ā são ambos reconhecíveis, então A é decidível.

**Prova**: 
```
Decisor para A:
1. Simule reconhecedor de A e reconhecedor de Ā em paralelo
2. Um deles eventualmente aceita
3. Se reconhecedor de A aceita, aceita
4. Se reconhecedor de Ā aceita, rejeita
```

**Corolário**: Como A_TM é reconhecível mas indecidível, seu complemento **não é reconhecível**.

---

## 7. Exercícios

### Exercício 1
Prove que HALT_TM = {⟨M, w⟩ | M para em w} é indecidível por redução de A_TM.

### Exercício 2
Use o Teorema de Rice para mostrar que os seguintes problemas são indecidíveis:
- a) {⟨M⟩ | L(M) contém pelo menos 10 strings}
- b) {⟨M⟩ | L(M) é infinita}

### Exercício 3
Prove que EQ_TM = {⟨M1, M2⟩ | L(M1) = L(M2)} é indecidível.

### Exercício 4
Explique por que o problema "M tem exatamente 7 estados?" é decidível, mesmo sendo uma propriedade de MTs.

### Exercício 5
Mostre que se A ≤_m B e B ≤_m C, então A ≤_m C (transitividade).

---

## 8. Resumo

| Linguagem | Decidível? | Reconhecível? |
|-----------|------------|---------------|
| Regulares | ✓ | ✓ |
| Livres de Contexto | ✓ | ✓ |
| A_TM | ✗ | ✓ |
| Complemento de A_TM | ✗ | ✗ |
| HALT_TM | ✗ | ✓ |
| E_TM | ✗ | ✗ |
| EQ_TM | ✗ | ✗ |

---

## 9. Referências
- Sipser, M. "Introduction to the Theory of Computation" - Capítulos 4 e 5
- Hopcroft, J. E., et al. "Introduction to Automata Theory, Languages, and Computation"
- Lewis, H. R., Papadimitriou, C. H. "Elements of the Theory of Computation"

---

## Próxima Aula
Aula 15: Teses de Church e Turing - Limites da Computação

# Aula 15 - Teses de Church e Turing

## Tema: Limites da Computação e Aspectos Históricos

### Objetivos da Aula
- Compreender as Teses de Church e Turing
- Explorar diferentes modelos de computação
- Entender os limites fundamentais da computação
- Conhecer o contexto histórico e os pioneiros da computação

---

## 1. Contexto Histórico

### 1.1 O Problema da Decisão (Entscheidungsproblem)

Em 1928, David Hilbert propôs o **Entscheidungsproblem**:
> *Existe um algoritmo que determine se uma fórmula matemática arbitrária é válida?*

**Contexto**: Hilbert buscava formalizar toda a matemática e provar sua consistência e completude.

**Resultado**: Em 1936, tanto Church quanto Turing mostraram independentemente que **NÃO existe tal algoritmo**.

### 1.2 Cronologia dos Eventos

| Ano | Evento | Pesquisador |
|-----|--------|-------------|
| 1900 | 23 Problemas de Hilbert | David Hilbert |
| 1928 | Entscheidungsproblem formulado | Hilbert & Ackermann |
| 1931 | Teoremas da Incompletude | Kurt Gödel |
| 1936 | Cálculo Lambda | Alonzo Church |
| 1936 | Máquina de Turing | Alan Turing |
| 1936 | Indecidibilidade provada | Church & Turing |
| 1937 | Equivalência demonstrada | Turing |

---

## 2. A Tese de Church-Turing

### 2.1 Enunciado Informal

> *"Todo algoritmo efetivamente computável pode ser executado por uma Máquina de Turing."*

### 2.2 Formulações Equivalentes

**Tese de Church (1936)**:
- Toda função efetivamente computável é λ-computável (Cálculo Lambda)

**Tese de Turing (1936)**:
- Toda função efetivamente computável pode ser computada por uma Máquina de Turing

**Tese de Church-Turing (unificada)**:
- Todos os modelos razoáveis de computação são equivalentes em poder computacional

### 2.3 Observações Importantes

1. **Não é um teorema**: Não pode ser provada matematicamente, pois "efetivamente computável" é um conceito intuitivo

2. **Evidência empírica**: Todos os modelos de computação propostos até hoje são equivalentes a MTs

3. **Aceita universalmente**: Nenhum contraexemplo foi encontrado em quase 90 anos

4. **Fundamental**: Define o que significa "computável"

---

## 3. Modelos de Computação Equivalentes

### 3.1 Cálculo Lambda (λ-calculus)

**Criador**: Alonzo Church (1936)

**Conceito**: Sistema formal baseado em funções e aplicação de funções

**Sintaxe básica**:
```
Expressões:
  x           (variável)
  λx.M        (abstração - define função)
  M N         (aplicação - aplica função)
```

**Exemplo**: Função identidade
```
λx.x
```

**Exemplo**: Função que aplica f duas vezes
```
λf.λx.f(f x)
```

**Poder computacional**: Equivalente a Máquinas de Turing

### 3.2 Funções Recursivas (Gödel-Kleene)

**Criadores**: Kurt Gödel, Stephen Kleene (1930s)

**Conceito**: Funções construídas a partir de:
1. Funções básicas (zero, sucessor, projeção)
2. Composição
3. Recursão primitiva
4. Minimização (operador μ)

**Exemplo**: Soma
```
soma(0, y) = y
soma(s(x), y) = s(soma(x, y))
```

**Poder computacional**: Equivalente a Máquinas de Turing

### 3.3 Gramáticas Irrestritas (Tipo 0)

**Conceito**: Gramáticas sem restrições nas regras de produção

**Regras**: α → β onde α, β ∈ (V ∪ Σ)* e α contém pelo menos uma variável

**Poder computacional**: Equivalente a Máquinas de Turing

### 3.4 Linguagens de Programação Modernas

**Python, Java, C++, etc.**:
- Turing-completas
- Podem computar tudo que uma MT pode computar
- Sintaxe mais conveniente, mas mesmo poder teórico

**Exemplo**: Python é Turing-completo porque tem:
- Estruturas de controle (if, while)
- Memória arbitrária (listas, dicionários)
- Recursão

### 3.5 Outros Modelos

1. **Autômatos Celulares** (Conway's Game of Life)
2. **Sistemas de Reescrita** (Post, Markov)
3. **Máquinas de Registradores**
4. **Linguagem Assembly**
5. **Cálculo de Processos** (π-calculus)

**Todos** são equivalentes a Máquinas de Turing!

---

## 4. Limites da Computação

### 4.1 O que NÃO pode ser computado?

**Problemas Indecidíveis**:
- Problema da Parada (Halting Problem)
- Equivalência de programas
- Correção de programas
- Terminação de programas

**Teorema de Rice (Generalização)**:
> *Toda propriedade não trivial sobre linguagens computáveis é indecidível*

### 4.2 Hierarquia Aritmética

Classifica problemas por "nível de indecidibilidade":

```
Σ₀ = Π₀ = Δ₀ : Decidíveis

Σ₁ : Reconhecíveis (ex: A_TM)
Π₁ : Co-reconhecíveis (ex: complemento de A_TM)

Σ₂, Π₂, ...  : Níveis superiores de indecidibilidade
```

### 4.3 Problemas ainda mais difíceis

**Problemas não computáveis**:
- Verdade aritmética (Teorema de Tarski)
- Busy Beaver function (para valores grandes)

---

## 5. A Tese de Church-Turing Estendida

### 5.1 Versão Forte (Physical Church-Turing Thesis)

> *"Toda função fisicamente computável pode ser eficientemente computada por uma Máquina de Turing."*

**Controversa**: Questões sobre computação quântica

### 5.2 Computação Quântica

**Pergunta**: Computadores quânticos violam a Tese de Church-Turing?

**Resposta**: 
- **Não** para a tese original (podem simular tudo que MTs simulam)
- **Talvez** para a versão estendida (podem ser exponencialmente mais rápidos)

**Algoritmos quânticos famosos**:
- Algoritmo de Shor (fatoração em tempo polinomial)
- Algoritmo de Grover (busca quadraticamente mais rápida)

### 5.3 Outros Modelos Não-Clássicos

**Computação DNA**: Mesma classe de problemas, diferente substrato físico

**Computação Analógica**: Pode resolver alguns problemas mais rapidamente, mas mesma classe de decidibilidade

**Hipercomputação**: Modelos teóricos que "quebrariam" Church-Turing, mas sem realização física conhecida

---

## 6. Aspectos Filosóficos

### 6.1 A Mente Humana é Computável?

**Posições**:

**Funcionalismo**: 
- A mente é uma máquina de Turing
- Consciência é um processo computacional

**Argumento de Penrose**:
- Humanos podem reconhecer verdades não computáveis
- Consciência usa fenômenos quânticos

**Debate continua**: Sem consenso na comunidade científica

### 6.2 Implicações da Tese

1. **Universalidade**: Um único modelo de computação é suficiente

2. **Limites**: Existem problemas fundamentalmente insolúveis

3. **Algoritmos**: Definição precisa do que é um algoritmo

4. **Complexidade**: Base para teoria de complexidade computacional

---

## 7. Pioneiros da Computação

### 7.1 Alan Turing (1912-1954)

**Contribuições**:
- Máquina de Turing (1936)
- Teste de Turing (IA)
- Quebra do código Enigma (WWII)
- Fundamentos da computação moderna

**Frase célebre**:
> *"We can only see a short distance ahead, but we can see plenty there that needs to be done."*

### 7.2 Alonzo Church (1903-1995)

**Contribuições**:
- Cálculo Lambda (1936)
- Tese de Church
- Professor de Turing em Princeton

### 7.3 Kurt Gödel (1906-1978)

**Contribuições**:
- Teoremas da Incompletude (1931)
- Funções recursivas
- Mostrou limites da matemática formal

### 7.4 John von Neumann (1903-1957)

**Contribuições**:
- Arquitetura de von Neumann
- Computador de programa armazenado
- Teoria dos jogos

### 7.5 Ada Lovelace (1815-1852)

**Contribuições**:
- Primeira programadora
- Visionária sobre potencial dos computadores
- Trabalhou com Charles Babbage

---

## 8. Computadores Universais

### 8.1 Máquina Universal de Turing

**Conceito**: Uma MT U que pode simular qualquer outra MT M

**Input**: ⟨M, w⟩ (descrição de M e input w)

**Output**: Mesmo que M(w)

**Importância**: Prova que um único computador pode executar qualquer programa

### 8.2 Analogia com Computadores Modernos

**Computador Universal** ≈ **Computador de Propósito Geral**

- Hardware fixo
- Software variável
- Pode executar qualquer algoritmo (que caiba na memória)

---

## 9. Exercícios

### Exercício 1
Explique a Tese de Church-Turing com suas próprias palavras. Por que não é um teorema?

### Exercício 2
Compare três modelos de computação diferentes e explique por que são equivalentes.

### Exercício 3
Discuta: "Se a Tese de Church-Turing está correta, alguns problemas são fundamentalmente insolúveis por qualquer computador, não importa quão avançado."

### Exercício 4
Pesquise sobre computação quântica e explique se ela viola a Tese de Church-Turing.

### Exercício 5
Descreva a Máquina Universal de Turing e sua importância histórica.

---

## 10. Cronologia da Computação

```
1642 - Pascalina (Blaise Pascal)
1833 - Máquina Analítica (Charles Babbage)
1936 - Máquina de Turing (Alan Turing)
1936 - Cálculo Lambda (Alonzo Church)
1945 - ENIAC (primeiro computador eletrônico)
1945 - Arquitetura von Neumann
1950 - Teste de Turing
1956 - Nascimento da IA (Dartmouth Conference)
1965 - Lei de Moore
1970s - Microprocessadores
1980s - PCs pessoais
1990s - Internet
2000s - Computação em nuvem
2010s - IA moderna, Deep Learning
2020s - Computação quântica comercial
```

---

## 11. Referências Principais

### Artigos Originais
- Turing, A. M. (1936). "On Computable Numbers, with an Application to the Entscheidungsproblem"
- Church, A. (1936). "An Unsolvable Problem of Elementary Number Theory"

### Livros
- Sipser, M. "Introduction to the Theory of Computation"
- Hopcroft, J. E., et al. "Introduction to Automata Theory"
- Petzold, C. "The Annotated Turing"

### Recursos Online
- Stanford Encyclopedia of Philosophy - Church-Turing Thesis
- Computerphile (YouTube) - vídeos sobre Turing

---

## 12. Questões para Reflexão

1. Se humanos podem resolver o Problema da Parada intuitivamente em casos simples, isso significa que somos mais poderosos que Máquinas de Turing?

2. O que aconteceria se alguém descobrisse um modelo de computação mais poderoso que Máquinas de Turing?

3. Como a Tese de Church-Turing impacta a busca por IA forte?

4. Problemas NP-completos são computáveis mas (aparentemente) intratáveis. Qual a diferença para problemas indecidíveis?

---

## Próxima Aula
Aula 16: Aplicações em Compiladores e Revisão Geral

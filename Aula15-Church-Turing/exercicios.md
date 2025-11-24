# Exercícios - Aula 15: Teses de Church e Turing

## Exercícios Teóricos

### 1. Conceitos Fundamentais

**a)** Explique com suas próprias palavras o que significa a Tese de Church-Turing.

**b)** Por que a Tese de Church-Turing não pode ser provada matematicamente como um teorema?

**c)** Qual evidência temos de que a Tese de Church-Turing está correta?

**d)** O que aconteceria na teoria da computação se alguém descobrisse um contraexemplo para a Tese?

---

### 2. Contexto Histórico

**a)** O que era o "Entscheidungsproblem" de Hilbert?

**b)** Explique como Church e Turing responderam ao Entscheidungsproblem.

**c)** Por que os Teoremas da Incompletude de Gödel (1931) foram importantes para o desenvolvimento da computação?

**d)** Pesquise sobre a vida de Alan Turing e descreva três contribuições importantes dele para a ciência.

---

### 3. Modelos de Computação

**a)** Liste cinco modelos de computação que são equivalentes à Máquina de Turing.

**b)** Explique brevemente como funciona o Cálculo Lambda de Church.

**c)** O que significa dizer que uma linguagem de programação é "Turing-completa"?

**d)** Dê exemplos de:
   - Uma linguagem Turing-completa
   - Um sistema que NÃO é Turing-completo (e explique por quê)

---

### 4. Máquina Universal de Turing

**a)** O que é uma Máquina Universal de Turing?

**b)** Qual a importância histórica e prática da Máquina Universal?

**c)** Como a Máquina Universal se relaciona com computadores modernos?

**d)** Descreva em alto nível como U (Máquina Universal) simula M (outra MT) em input w.

---

### 5. Limites da Computação

**a)** Explique a diferença entre:
   - Problema indecidível
   - Problema computacionalmente intratável (ex: NP-completo)
   - Problema não computável

**b)** Dê três exemplos de problemas indecidíveis.

**c)** O Teorema de Rice estabelece limites para propriedades de linguagens. Enuncie e explique o teorema.

**d)** Para cada propriedade abaixo, determine se é decidível e justifique:
   - i) "A MT M tem exatamente 10 estados"
   - ii) "L(M) contém a string 'hello'"
   - iii) "M sempre para em menos de 100 passos"
   - iv) "L(M) é infinita"

---

### 6. Tese Estendida

**a)** O que é a "Tese de Church-Turing Forte" (Physical Church-Turing Thesis)?

**b)** Computação quântica viola a Tese de Church-Turing? Explique.

**c)** Qual a diferença entre "computável" e "eficientemente computável"?

**d)** Pesquise sobre o algoritmo de Shor e explique sua relevância para computação quântica.

---

### 7. Aspectos Filosóficos

**a)** Discuta: "A mente humana é uma Máquina de Turing?"

**b)** Explique o argumento de Roger Penrose sobre consciência e computação.

**c)** O que é o "Teste de Turing"? Ele é um bom critério para inteligência artificial?

**d)** Se a Tese de Church-Turing está correta, o que isso implica sobre os limites da inteligência artificial?

---

## Exercícios Práticos

### 8. Cálculo Lambda

**a)** No Cálculo Lambda, escreva uma expressão para:
   - Função identidade: f(x) = x
   - Função constante: f(x) = 5
   - Composição: f(g(x))

**b)** Avalie a seguinte expressão lambda:
```
(λx.λy.x + y) 3 4
```

**c)** Mostre que o Cálculo Lambda pode representar booleanos:
```
TRUE = λx.λy.x
FALSE = λx.λy.y
```
Como representar NOT, AND, OR?

---

### 9. Funções Recursivas

**a)** Defina recursivamente as seguintes funções:
   - Fatorial: fact(n)
   - Fibonacci: fib(n)
   - Potência: pow(x, n)

**b)** Mostre que a função de Ackermann não é primitiva recursiva:
```
A(0, n) = n + 1
A(m, 0) = A(m-1, 1)  para m > 0
A(m, n) = A(m-1, A(m, n-1))  para m, n > 0
```
Calcule: A(2, 2), A(3, 1)

---

### 10. Equivalência de Modelos

**a)** Escolha um algoritmo simples (ex: busca linear) e implemente usando:
   - Pseudocódigo de alto nível
   - Descrição de Máquina de Turing
   - Cálculo Lambda (opcional)

**b)** Argumente que todas as implementações computam a mesma função.

---

### 11. Simulação de Máquina Universal

Implemente em Python uma simulação simplificada de Máquina Universal:

```python
def maquina_universal(descricao_M, input_w, max_steps=1000):
    """
    Simula uma Máquina Universal de Turing
    
    descricao_M: dicionário descrevendo a MT M
        - 'estados': conjunto de estados
        - 'alfabeto': alfabeto da fita
        - 'transicoes': dicionário de transições
        - 'inicial': estado inicial
        - 'aceita': estado de aceitação
        - 'rejeita': estado de rejeição
    
    input_w: string de entrada
    
    max_steps: limite de passos (para evitar loop infinito)
    
    Retorna: 'aceita', 'rejeita', ou 'timeout'
    """
    # Seu código aqui
    pass


# Teste com uma MT simples
mt_exemplo = {
    'estados': {'q0', 'q1', 'q_aceita', 'q_rejeita'},
    'alfabeto': {'0', '1', '_'},
    'transicoes': {
        ('q0', '1'): ('q1', '1', 'D'),
        ('q0', '0'): ('q0', '0', 'D'),
        ('q0', '_'): ('q_aceita', '_', 'P'),
        ('q1', '1'): ('q1', '1', 'D'),
        ('q1', '0'): ('q0', '0', 'D'),
        ('q1', '_'): ('q_rejeita', '_', 'P'),
    },
    'inicial': 'q0',
    'aceita': 'q_aceita',
    'rejeita': 'q_rejeita'
}

# Testes
print(maquina_universal(mt_exemplo, '010'))   # ?
print(maquina_universal(mt_exemplo, '0110'))  # ?
```

---

### 12. Verificador de Turing-Completude

Crie uma checklist para determinar se um sistema é Turing-completo:

```python
def verifica_turing_completo(sistema):
    """
    Verifica se um sistema de computação é Turing-completo
    
    Critérios:
    1. Pode ler/escrever em memória arbitrariamente grande
    2. Tem estruturas condicionais (if/then)
    3. Tem loops/recursão ilimitada
    4. Pode realizar operações aritméticas básicas
    
    sistema: dicionário com características do sistema
    
    Retorna: True se provavelmente Turing-completo
    """
    # Seu código aqui
    pass

# Exemplos
python_features = {
    'memoria_arbitraria': True,
    'condicionais': True,
    'loops': True,
    'recursao': True,
    'aritmetica': True
}

html_features = {
    'memoria_arbitraria': False,
    'condicionais': False,
    'loops': False,
    'recursao': False,
    'aritmetica': False
}

print(f"Python é Turing-completo? {verifica_turing_completo(python_features)}")
print(f"HTML é Turing-completo? {verifica_turing_completo(html_features)}")
```

---

## Exercícios de Pesquisa

### 13. Computação Quântica

Pesquise e responda:

**a)** Qual a diferença fundamental entre um bit clássico e um qubit?

**b)** O que é superposição quântica e entrelaçamento?

**c)** Explique o algoritmo de Shor (fatoração de números primos).

**d)** Quais problemas a computação quântica pode resolver mais rapidamente? Quais não?

**e)** Qual o estado atual da computação quântica prática (2025)?

---

### 14. História da Computação

Crie uma linha do tempo detalhada incluindo:

- Máquinas mecânicas (Pascalina, Babbage)
- Desenvolvimentos teóricos (Turing, Church, Gödel)
- Primeiros computadores eletrônicos (ENIAC, UNIVAC)
- Transistores e circuitos integrados
- Microprocessadores
- Computadores pessoais
- Internet
- Smartphones
- Computação em nuvem
- IA moderna

Para cada evento, inclua: ano, inventor/criador, importância.

---

### 15. Outros Modelos de Computação

Pesquise sobre um dos seguintes modelos e escreva um resumo:

**a)** Autômatos Celulares (Game of Life de Conway)

**b)** Sistemas de Reescrita (Sistemas de Post)

**c)** Máquinas de Registradores

**d)** Cálculo de Processos (π-calculus)

**e)** Computação DNA

**Seu resumo deve incluir**:
- Como funciona o modelo
- Equivalência com Máquinas de Turing
- Aplicações práticas
- Curiosidades

---

## Exercícios Avançados

### 16. Busy Beaver

A função Busy Beaver BB(n) é definida como o máximo de 1s que uma MT com n estados pode escrever antes de parar.

**a)** Por que BB(n) não é computável?

**b)** Quais valores conhecidos de BB(n) temos?

**c)** Qual a relação entre Busy Beaver e o Problema da Parada?

---

### 17. Hierarquia Aritmética

**a)** Explique a Hierarquia Aritmética (Σ₀, Σ₁, Π₁, etc.)

**b)** Classifique os seguintes problemas:
   - Decidíveis simples
   - A_TM
   - Complemento de A_TM
   - "Existe MT que aceita todas as strings?"

**c)** Como a Hierarquia se relaciona com os limites da computação?

---

### 18. Teorema da Incompletude de Gödel

**a)** Enuncie os dois Teoremas da Incompletude de Gödel.

**b)** Como esses teoremas se relacionam com a computação?

**c)** Explique a conexão entre incompletude e indecidibilidade.

---

### 19. Discussão Filosófica

Escreva um ensaio (500-1000 palavras) sobre um dos tópicos:

**a)** "Limites da IA: O que a Tese de Church-Turing nos diz sobre inteligência artificial forte?"

**b)** "Determinismo vs. Livre Arbítrio: Implicações da Tese de Church-Turing"

**c)** "O Futuro da Computação: Além de Turing?"

---

### 20. Projeto Final

Escolha um dos projetos:

**Projeto A**: Implemente um interpretador para Cálculo Lambda em Python

**Projeto B**: Crie uma visualização interativa de Máquina Universal de Turing

**Projeto C**: Desenvolva um simulador educacional comparando diferentes modelos de computação

**Projeto D**: Pesquise e apresente sobre um pioneiro da computação não mencionado na aula

---

## Dicas e Recursos

### Para o Exercício 8 (Cálculo Lambda)
- Estude sobre "Church encoding" para representar números e booleanos
- Ferramenta online: Lambda Calculator

### Para o Exercício 13 (Computação Quântica)
- IBM Quantum Experience (simuladores online)
- Curso: Quantum Computing for Computer Scientists

### Para o Exercício 14 (História)
- Documentário: "The Secret Life of Machines"
- Livro: "The Innovators" por Walter Isaacson

### Para o Exercício 19 (Filosofia)
- Livro: "Gödel, Escher, Bach" por Douglas Hofstadter
- Artigo: "Computing Machinery and Intelligence" por Turing

# 📚 Linguagens Formais e Autômatos

> Material completo da disciplina com teoria, exercícios e implementações práticas

## 🚀 Como Usar

### Opção 1: Interface Gráfica (Recomendado)

Execute o launcher centralizado:

```bash
python launcher.py
```

A interface gráfica permite:
- 📖 Navegar entre as aulas
- 📝 Abrir materiais teóricos e exercícios
- ▶️ Executar exemplos interativos
- 👁️ Visualizar saída em tempo real

### Opção 2: Linha de Comando

Navegue até a pasta da aula desejada e execute:

```bash
# Aula 12
cd Aula12-Decidibilidade
python exemplos.py

# Aula 14
cd Aula14-Indecidibilidade
python exemplos.py

# Aula 15
cd Aula15-Church-Turing
python exemplos.py

# Aula 16
cd Aula16-Aplicacoes-Revisao
python exemplos.py
```

---

## 📂 Estrutura do Projeto

```
Linguagens-Formais/
│
├── launcher.py                    # 🎯 Interface gráfica centralizada
├── README.md                      # Este arquivo
│
├── Aula12-Decidibilidade/
│   ├── README.md                  # Material teórico
│   ├── exercicios.md              # Lista de exercícios
│   └── exemplos.py                # Implementações práticas
│
├── Aula14-Indecidibilidade/
│   ├── README.md
│   ├── exercicios.md
│   └── exemplos.py
│
├── Aula15-Church-Turing/
│   ├── README.md
│   ├── exercicios.md
│   └── exemplos.py
│
└── Aula16-Aplicacoes-Revisao/
    ├── README.md
    ├── exercicios.md
    └── exemplos.py
```

---

## 📖 Conteúdo das Aulas

### Aula 12 - Decidibilidade e Indecidibilidade
**Tema:** Problemas Decidíveis

**Tópicos:**
- Conceitos fundamentais de decidibilidade
- Problemas decidíveis em Autômatos Finitos (AFD/AFN)
- Problemas decidíveis em Gramáticas Livres de Contexto (GLC)
- Algoritmo CYK (Cocke-Younger-Kasami)
- Propriedades de fechamento

**Implementações:**
- ✅ Simulador de AFD completo
- ✅ Verificador de linguagem vazia
- ✅ Verificador de linguagem finita
- ✅ Algoritmo de equivalência de AFDs
- ✅ Algoritmo CYK para GLCs

---

### Aula 14 - Decidibilidade e Indecidibilidade
**Tema:** Problemas Decidíveis, Indecidíveis e Redução

**Tópicos:**
- Problema da Parada (Halting Problem)
- Técnicas de redução de Turing
- Teorema de Rice
- Problema da Correspondência de Post (PCP)
- Hierarquia aritmética
- Linguagens não reconhecíveis

**Implementações:**
- ✅ Simulador de Máquina de Turing
- ✅ Demonstrações de redução (A_TM ≤_m E_TM, etc.)
- ✅ Verificador de propriedades decidíveis
- ✅ Solver para PCP (força bruta limitada)

---

### Aula 15 - Teses de Church e Turing
**Tema:** Limites da Computação e Aspectos Históricos

**Tópicos:**
- Tese de Church-Turing
- Modelos equivalentes de computação
- Máquina Universal de Turing
- Cálculo Lambda (λ-calculus)
- História da computação
- Pioneiros: Alan Turing, Alonzo Church, Kurt Gödel
- Computação quântica e limites da tese

**Implementações:**
- ✅ Máquina Universal de Turing
- ✅ Interpretador básico de Cálculo Lambda
- ✅ Verificador de Turing-completude
- ✅ Comparação entre modelos de computação

---

### Aula 16 - Aplicações e Revisão
**Tema:** Aplicações em Compiladores e Revisão Geral

**Tópicos:**
- Análise léxica (Lexer) com expressões regulares
- Análise sintática (Parser) com GLCs
- Análise semântica e tabela de símbolos
- Arquitetura de compiladores
- Revisão completa da disciplina
- Hierarquia de Chomsky
- Problemas de decisão

**Implementações:**
- ✅ **Mini-compilador completo**
  - Analisador léxico (tokenização)
  - Parser recursivo descendente
  - Interpretador de expressões
  - Tabela de símbolos
- ✅ Exemplos práticos de todas as aulas

---

## 🎯 Conceitos Principais

### Hierarquia de Chomsky

| Tipo | Nome | Gramática | Autômato | Exemplo |
|------|------|-----------|----------|---------|
| 3 | Regular | A → aB \| a | AFD, AFN | a*b* |
| 2 | Livre de Contexto | A → α | AP | a^n b^n |
| 1 | Sensível ao Contexto | αAβ → αγβ | ASC | a^n b^n c^n |
| 0 | Irrestrita | α → β | MT | Qualquer |

### Decidibilidade

```
┌─────────────────────────────────────────┐
│   Todas as Linguagens                   │
│  ┌───────────────────────────────────┐  │
│  │  Reconhecíveis (RE)               │  │
│  │ ┌──────────────────────────────┐  │  │
│  │ │  Decidíveis (Recursivas)     │  │  │
│  │ │ ┌─────────────────────────┐  │  │  │
│  │ │ │  Livres de Contexto     │  │  │  │
│  │ │ │ ┌────────────────────┐  │  │  │  │
│  │ │ │ │    Regulares       │  │  │  │  │
│  │ │ │ └────────────────────┘  │  │  │  │
│  │ │ └─────────────────────────┘  │  │  │
│  │ └──────────────────────────────┘  │  │
│  └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

### Problemas Decidíveis vs Indecidíveis

| Problema | AFD | GLC | MT |
|----------|-----|-----|-----|
| Aceitação | ✅ | ✅ | ❌ |
| Vazio | ✅ | ✅ | ❌ |
| Finitude | ✅ | ✅ | ❌ |
| Equivalência | ✅ | ❌ | ❌ |
| Ambiguidade | N/A | ❌ | N/A |

---

## 🛠️ Requisitos

- Python 3.7 ou superior
- tkinter (geralmente incluído no Python)
- Nenhuma dependência externa adicional!

### Verificar instalação:

```bash
python --version
python -m tkinter  # Deve abrir uma janela de teste
```

---

## 💡 Dicas de Estudo

### Para cada aula:

1. **📖 Leia o material teórico** (`README.md`)
   - Conceitos fundamentais
   - Teoremas e provas
   - Exemplos didáticos

2. **💻 Execute os exemplos** (`exemplos.py`)
   - Veja as implementações funcionando
   - Modifique os parâmetros
   - Experimente novos casos

3. **📝 Resolva os exercícios** (`exercicios.md`)
   - Teóricos: conceitos e provas
   - Práticos: implementações
   - Avançados: desafios

4. **🔄 Pratique e revise**
   - Implemente suas próprias versões
   - Compare com as soluções
   - Teste casos extremos

---

## 🎓 Recursos Adicionais

### Livros Recomendados
1. **Sipser, M.** - "Introduction to the Theory of Computation"
2. **Hopcroft, J. E., et al.** - "Introduction to Automata Theory, Languages, and Computation"
3. **Aho, A. V., et al.** - "Compilers: Principles, Techniques, and Tools" (Dragon Book)

### Ferramentas Online
- **JFLAP** - Simulador de autômatos
- **regex101.com** - Testador de expressões regulares
- **ANTLR** - Gerador de parsers

### Vídeos e Tutoriais
- MIT OpenCourseWare - Theory of Computation
- Computerphile (YouTube) - Turing Machines
- Neso Academy - Formal Languages

---

## 🤝 Contribuindo

Este é um material educacional. Sugestões e melhorias são bem-vindas!

---

## 📄 Licença

Material educacional para uso acadêmico.

---

## 👨‍🏫 Sobre

Material desenvolvido para a disciplina de **Linguagens Formais e Autômatos**.

**Aulas incluídas:**
- Aula 12: Decidibilidade
- Aula 14: Indecidibilidade e Redução
- Aula 15: Teses de Church e Turing
- Aula 16: Aplicações em Compiladores

---

## 🚀 Comece Agora!

```bash
# Clone ou navegue até o diretório
cd Linguagens-Formais

# Execute a interface gráfica
python launcher.py
```

**Bons estudos! 📚✨**

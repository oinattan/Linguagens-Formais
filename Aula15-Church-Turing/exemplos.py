# -*- coding: utf-8 -*-
# Exemplos de Implementação - Aula 15: Teses de Church e Turing

"""
EXEMPLOS EDUCACIONAIS:
- Simulação de Máquina Universal de Turing
- Interpretador básico de Cálculo Lambda
- Comparação entre modelos de computação
- Demonstração de Turing-completude
"""

import re
from typing import Dict, Set, Tuple, Optional, Any


# ===== MÁQUINA UNIVERSAL DE TURING =====

class MaquinaDeTuring:
    """Representação de uma Máquina de Turing"""
    
    def __init__(self, estados: Set[str], alfabeto: Set[str], 
                 transicoes: Dict, inicial: str, aceita: str, rejeita: str):
        self.estados = estados
        self.alfabeto = alfabeto
        self.transicoes = transicoes
        self.inicial = inicial
        self.aceita = aceita
        self.rejeita = rejeita
    
    def __repr__(self):
        return f"MT({len(self.estados)} estados, alfabeto={self.alfabeto})"


class MaquinaUniversal:
    """Simulação de Máquina Universal de Turing"""
    
    @staticmethod
    def simula(mt: MaquinaDeTuring, input_str: str, max_steps: int = 1000) -> str:
        """
        Simula uma MT em um input
        
        Esta é a essência da Máquina Universal:
        Um único programa que pode simular QUALQUER outra MT!
        """
        # Inicializa configuração
        fita = list(input_str) + ['_']
        posicao = 0
        estado = mt.inicial
        passos = 0
        
        # Log inicial
        print(f"\n{'='*60}")
        print(f"SIMULANDO: {mt}")
        print(f"Input: '{input_str}'")
        print(f"{'='*60}")
        
        while passos < max_steps:
            # Mostra configuração atual
            if passos < 10 or passos % 100 == 0:
                fita_str = ''.join(fita)
                print(f"Passo {passos:4d}: {estado:10s} | {fita_str[:50]}")
                print(f"{'':17s}   {' ' * posicao}^")
            
            # Verifica estados de parada
            if estado == mt.aceita:
                print(f"\n[OK] ACEITA apos {passos} passos")
                return 'aceita'
            if estado == mt.rejeita:
                print(f"\n[X] REJEITA apos {passos} passos")
                return 'rejeita'
            
            # Expande fita se necessário
            if posicao < 0:
                fita = ['_'] + fita
                posicao = 0
            if posicao >= len(fita):
                fita.append('_')
            
            # Lê símbolo
            simbolo = fita[posicao]
            
            # Busca transição
            chave = (estado, simbolo)
            if chave not in mt.transicoes:
                print(f"\n✗ REJEITA (sem transição) após {passos} passos")
                return 'rejeita'
            
            novo_estado, escreve, direcao = mt.transicoes[chave]
            
            # Aplica transição
            fita[posicao] = escreve
            estado = novo_estado
            
            if direcao == 'D':
                posicao += 1
            elif direcao == 'E':
                posicao -= 1
            # 'P' = parado
            
            passos += 1
        
        print(f"\n[TIMEOUT] Nao terminou em {max_steps} passos")
        return 'timeout'


# ===== CÁLCULO LAMBDA =====

class ExpressaoLambda:
    """Representação de expressões do Cálculo Lambda"""
    pass


class Variavel(ExpressaoLambda):
    def __init__(self, nome: str):
        self.nome = nome
    
    def __repr__(self):
        return self.nome
    
    def __eq__(self, other):
        return isinstance(other, Variavel) and self.nome == other.nome


class Abstracao(ExpressaoLambda):
    def __init__(self, parametro: str, corpo: ExpressaoLambda):
        self.parametro = parametro
        self.corpo = corpo
    
    def __repr__(self):
        return f"lambda {self.parametro}.{self.corpo}"


class Aplicacao(ExpressaoLambda):
    def __init__(self, funcao: ExpressaoLambda, argumento: ExpressaoLambda):
        self.funcao = funcao
        self.argumento = argumento
    
    def __repr__(self):
        return f"({self.funcao} {self.argumento})"


class CalculoLambda:
    """Interpretador basico para Calculo Lambda"""
    
    @staticmethod
    def substituir(expr: ExpressaoLambda, variavel: str, valor: ExpressaoLambda) -> ExpressaoLambda:
        """Substitui variavel por valor em expressao"""
        if isinstance(expr, Variavel):
            return valor if expr.nome == variavel else expr
        
        elif isinstance(expr, Abstracao):
            if expr.parametro == variavel:
                return expr  # Variavel ligada, nao substitui
            else:
                novo_corpo = CalculoLambda.substituir(expr.corpo, variavel, valor)
                return Abstracao(expr.parametro, novo_corpo)
        
        elif isinstance(expr, Aplicacao):
            nova_funcao = CalculoLambda.substituir(expr.funcao, variavel, valor)
            novo_arg = CalculoLambda.substituir(expr.argumento, variavel, valor)
            return Aplicacao(nova_funcao, novo_arg)
        
        return expr
    
    @staticmethod
    def avaliar(expr: ExpressaoLambda, max_steps: int = 100) -> ExpressaoLambda:
        """Avalia expressao lambda (beta-reducao)"""
        passos = 0
        
        while passos < max_steps:
            # Tenta aplicar beta-redução
            if isinstance(expr, Aplicacao):
                funcao = expr.funcao
                argumento = expr.argumento
                
                # Se funcao eh abstracao, aplica
                if isinstance(funcao, Abstracao):
                    expr = CalculoLambda.substituir(funcao.corpo, funcao.parametro, argumento)
                    passos += 1
                    continue
                
                # Avalia funcao primeiro
                nova_funcao = CalculoLambda.avaliar(funcao, 1)
                if nova_funcao != funcao:
                    expr = Aplicacao(nova_funcao, argumento)
                    continue
                
                # Avalia argumento
                novo_arg = CalculoLambda.avaliar(argumento, 1)
                if novo_arg != argumento:
                    expr = Aplicacao(funcao, novo_arg)
                    continue
            
            # Nao ha mais reducoes
            break
        
        return expr


# ===== EXEMPLOS PRÉ-DEFINIDOS =====

# Funcoes Lambda famosas
IDENTIDADE = Abstracao('x', Variavel('x'))
TRUE = Abstracao('x', Abstracao('y', Variavel('x')))
FALSE = Abstracao('x', Abstracao('y', Variavel('y')))


# ===== VERIFICADOR DE TURING-COMPLETUDE =====

class VerificadorTuringCompleto:
    """Verifica se um sistema eh Turing-completo"""
    
    CRITERIOS = {
        'memoria_ilimitada': 'Pode acessar memoria arbitrariamente grande',
        'leitura_escrita': 'Pode ler e escrever dados',
        'condicionais': 'Tem estruturas condicionais (if/then/else)',
        'loops_ilimitados': 'Tem loops ou recursao sem limite predefinido',
        'aritmetica_basica': 'Pode realizar operacoes aritmeticas'
    }
    
    @staticmethod
    def verifica(sistema: Dict[str, bool]) -> Tuple[bool, list]:
        """
        Verifica se sistema satisfaz criterios de Turing-completude
        
        Retorna: (eh_completo, criterios_faltantes)
        """
        faltantes = []
        
        for criterio, descricao in VerificadorTuringCompleto.CRITERIOS.items():
            if not sistema.get(criterio, False):
                faltantes.append((criterio, descricao))
        
        return len(faltantes) == 0, faltantes
    
    @staticmethod
    def relatorio(nome: str, sistema: Dict[str, bool]):
        """Gera relatorio sobre Turing-completude"""
        print(f"\n{'='*60}")
        print(f"ANÁLISE: {nome}")
        print(f"{'='*60}")
        
        completo, faltantes = VerificadorTuringCompleto.verifica(sistema)
        
        print("\nCriterios:")
        for criterio, descricao in VerificadorTuringCompleto.CRITERIOS.items():
            status = "[OK]" if sistema.get(criterio, False) else "[X]"
            print(f"  {status} {descricao}")
        
        print(f"\nConclusao: {'[OK] TURING-COMPLETO' if completo else '[X] NAO EH TURING-COMPLETO'}")
        
        if faltantes:
            print("\nFaltam:")
            for _, desc in faltantes:
                print(f"  - {desc}")


# ===== EXEMPLOS DE USO =====

if __name__ == "__main__":
    print("=" * 70)
    print("EXEMPLOS - AULA 15: TESES DE CHURCH E TURING")
    print("=" * 70)
    
    # ===== EXEMPLO 1: Máquina Universal =====
    print("\n" + "=" * 70)
    print("EXEMPLO 1: MÁQUINA UNIVERSAL DE TURING")
    print("=" * 70)
    print("\nDemonstra o conceito fundamental:")
    print("Um único programa pode simular QUALQUER outra máquina!")
    
    # MT que aceita strings que terminam com '1'
    mt_termina_1 = MaquinaDeTuring(
        estados={'q0', 'q1', 'aceita', 'rejeita'},
        alfabeto={'0', '1', '_'},
        transicoes={
            ('q0', '0'): ('q0', '0', 'D'),
            ('q0', '1'): ('q0', '1', 'D'),
            ('q0', '_'): ('q1', '_', 'E'),  # Chegou no fim, volta
            ('q1', '1'): ('aceita', '1', 'P'),
            ('q1', '0'): ('rejeita', '0', 'P'),
        },
        inicial='q0',
        aceita='aceita',
        rejeita='rejeita'
    )
    
    # Simula com Máquina Universal
    universal = MaquinaUniversal()
    universal.simula(mt_termina_1, '0101', max_steps=50)
    universal.simula(mt_termina_1, '0100', max_steps=50)
    
    # ===== EXEMPLO 2: Cálculo Lambda =====
    print("\n" + "=" * 70)
    print("EXEMPLO 2: CALCULO LAMBDA")
    print("=" * 70)
    print("\nModelo alternativo de computacao (equivalente a MT)")
    
    print("\nFuncao Identidade: lambda x.x")
    print(f"  Representacao: {IDENTIDADE}")
    
    # Aplica identidade a um valor
    app = Aplicacao(IDENTIDADE, Variavel('a'))
    print(f"\n  Aplicação: {app}")
    resultado = CalculoLambda.avaliar(app)
    print(f"  Resultado: {resultado}")
    
    print("\nBooleanos em Church Encoding:")
    print(f"  TRUE  = lambda x.lambda y.x  = {TRUE}")
    print(f"  FALSE = lambda x.lambda y.y  = {FALSE}")
    
    # Funcao NOT
    NOT = Abstracao('b', Aplicacao(Aplicacao(Variavel('b'), FALSE), TRUE))
    print(f"\n  NOT = lambda b.(b FALSE TRUE) = {NOT}")
    
    # Aplica NOT a TRUE
    not_true = Aplicacao(NOT, TRUE)
    print(f"\n  NOT TRUE = {not_true}")
    resultado_not = CalculoLambda.avaliar(not_true, max_steps=10)
    print(f"  Resultado: {resultado_not}")
    
    # ===== EXEMPLO 3: Verificação de Turing-Completude =====
    print("\n" + "=" * 70)
    print("EXEMPLO 3: VERIFICADOR DE TURING-COMPLETUDE")
    print("=" * 70)
    
    # Python
    python = {
        'memoria_ilimitada': True,
        'leitura_escrita': True,
        'condicionais': True,
        'loops_ilimitados': True,
        'aritmetica_basica': True
    }
    VerificadorTuringCompleto.relatorio("Python", python)
    
    # HTML (não é Turing-completo)
    html = {
        'memoria_ilimitada': False,
        'leitura_escrita': False,
        'condicionais': False,
        'loops_ilimitados': False,
        'aritmetica_basica': False
    }
    VerificadorTuringCompleto.relatorio("HTML", html)
    
    # SQL (controverso - dialetos variam)
    sql = {
        'memoria_ilimitada': True,
        'leitura_escrita': True,
        'condicionais': True,
        'loops_ilimitados': False,  # SQL padrão não tem loops
        'aritmetica_basica': True
    }
    VerificadorTuringCompleto.relatorio("SQL (padrão)", sql)
    
    # Excel com macros
    excel_macros = {
        'memoria_ilimitada': True,
        'leitura_escrita': True,
        'condicionais': True,
        'loops_ilimitados': True,
        'aritmetica_basica': True
    }
    VerificadorTuringCompleto.relatorio("Excel com VBA", excel_macros)
    
    # ===== EXEMPLO 4: Comparação de Modelos =====
    print("\n" + "=" * 70)
    print("EXEMPLO 4: EQUIVALENCIA DE MODELOS")
    print("=" * 70)
    
    print("\nTodos esses modelos computam as MESMAS funcoes:")
    print("  1. Maquinas de Turing")
    print("  2. Calculo Lambda")
    print("  3. Funcoes Recursivas")
    print("  4. Gramaticas Tipo 0")
    print("  5. Python, Java, C++")
    print("  6. Assembly")
    print("  7. Automatos Celulares (Game of Life)")
    
    print("\nEsta eh a essencia da Tese de Church-Turing!")
    
    # ===== RESUMO FINAL =====
    print("\n" + "=" * 70)
    print("RESUMO: IMPLICACOES DA TESE DE CHURCH-TURING")
    print("=" * 70)
    print("""
    1. UNIVERSALIDADE:
       - Um unico modelo (MT) captura TODA computacao possivel
       - Nao importa o hardware ou linguagem - mesmo poder computacional
    
    2. LIMITES FUNDAMENTAIS:
       - Existem problemas que NENHUM computador pode resolver
       - Problema da Parada eh indecidivel para QUALQUER modelo
    
    3. EQUIVALENCIA:
       - Calculo Lambda == Maquinas de Turing == Python == ...
       - Podemos escolher o modelo mais conveniente para analise
    
    4. DEFINICAO DE ALGORITMO:
       - "Algoritmo" = programa de MT = expressao lambda = ...
       - Base rigorosa para teoria da computacao
    
    5. QUESTOES ABERTAS:
       - Computacao quantica nao quebra a tese (mesma classe de problemas)
       - Mas pode ser exponencialmente mais rapida (tese estendida)
    """)

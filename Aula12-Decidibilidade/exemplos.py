# -*- coding: utf-8 -*-
# Exemplos de Implementação - Aula 12: Decidibilidade

class AFD:
    """Classe para representar um Autômato Finito Determinístico"""
    
    def __init__(self, estados, alfabeto, transicoes, inicial, finais):
        self.estados = estados
        self.alfabeto = alfabeto
        self.transicoes = transicoes
        self.inicial = inicial
        self.finais = finais
    
    def simula(self, string):
        """Simula o AFD em uma string e retorna True se aceita"""
        estado_atual = self.inicial
        
        for simbolo in string:
            if simbolo not in self.alfabeto:
                return False
            estado_atual = self.transicoes.get((estado_atual, simbolo))
            if estado_atual is None:
                return False
        
        return estado_atual in self.finais
    
    def linguagem_vazia(self):
        """Verifica se a linguagem aceita pelo AFD é vazia"""
        # Usa BFS para verificar se algum estado final é alcançável
        visitados = set()
        fila = [self.inicial]
        visitados.add(self.inicial)
        
        while fila:
            estado = fila.pop(0)
            
            if estado in self.finais:
                return False  # Encontrou estado final alcançável
            
            for simbolo in self.alfabeto:
                proximo = self.transicoes.get((estado, simbolo))
                if proximo and proximo not in visitados:
                    visitados.add(proximo)
                    fila.append(proximo)
        
        return True  # Nenhum estado final alcançável
    
    def linguagem_finita(self):
        """Verifica se a linguagem aceita pelo AFD é finita"""
        # Encontra estados alcançáveis a partir do inicial
        alcancaveis = self._estados_alcancaveis()
        
        # Encontra estados que podem alcançar estados finais
        produtivos = self._estados_produtivos()
        
        # Estados úteis = alcançáveis ∩ produtivos
        uteis = alcancaveis & produtivos
        
        # Verifica se existe ciclo entre estados úteis
        return not self._tem_ciclo_em_estados_uteis(uteis)
    
    def _estados_alcancaveis(self):
        """Retorna conjunto de estados alcançáveis a partir do inicial"""
        visitados = set()
        fila = [self.inicial]
        visitados.add(self.inicial)
        
        while fila:
            estado = fila.pop(0)
            for simbolo in self.alfabeto:
                proximo = self.transicoes.get((estado, simbolo))
                if proximo and proximo not in visitados:
                    visitados.add(proximo)
                    fila.append(proximo)
        
        return visitados
    
    def _estados_produtivos(self):
        """Retorna estados que podem alcançar estados finais"""
        produtivos = set(self.finais)
        alterado = True
        
        while alterado:
            alterado = False
            for (origem, simbolo), destino in self.transicoes.items():
                if destino in produtivos and origem not in produtivos:
                    produtivos.add(origem)
                    alterado = True
        
        return produtivos
    
    def _tem_ciclo_em_estados_uteis(self, uteis):
        """Verifica se existe ciclo entre estados úteis"""
        for estado in uteis:
            visitados = set()
            if self._dfs_detecta_ciclo(estado, estado, visitados, uteis):
                return True
        return False
    
    def _dfs_detecta_ciclo(self, estado_inicial, estado_atual, visitados, uteis):
        """DFS para detectar ciclos"""
        for simbolo in self.alfabeto:
            proximo = self.transicoes.get((estado_atual, simbolo))
            if proximo and proximo in uteis:
                if proximo == estado_inicial and estado_atual != estado_inicial:
                    return True
                if proximo not in visitados:
                    visitados.add(proximo)
                    if self._dfs_detecta_ciclo(estado_inicial, proximo, visitados, uteis):
                        return True
        return False


def equivalencia_afd(afd1, afd2):
    """Verifica se dois AFDs são equivalentes"""
    # Constrói AFD para a diferença simétrica
    # L(M1) △ L(M2) = (L(M1) - L(M2)) ∪ (L(M2) - L(M1))
    # Se vazio, então são equivalentes
    
    # Método simplificado: produto cartesiano dos estados
    estados_produto = set()
    for e1 in afd1.estados:
        for e2 in afd2.estados:
            estados_produto.add((e1, e2))
    
    # Estados finais do produto: (q1, q2) onde q1 ∈ F1 XOR q2 ∈ F2
    finais_produto = set()
    for e1, e2 in estados_produto:
        if (e1 in afd1.finais) != (e2 in afd2.finais):
            finais_produto.add((e1, e2))
    
    # Transições do produto
    transicoes_produto = {}
    alfabeto_uniao = afd1.alfabeto | afd2.alfabeto
    for e1, e2 in estados_produto:
        for simbolo in alfabeto_uniao:
            prox1 = afd1.transicoes.get((e1, simbolo))
            prox2 = afd2.transicoes.get((e2, simbolo))
            if prox1 and prox2:
                transicoes_produto[((e1, e2), simbolo)] = (prox1, prox2)
    
    # Cria AFD produto
    afd_produto = AFD(
        estados_produto,
        alfabeto_uniao,
        transicoes_produto,
        (afd1.inicial, afd2.inicial),
        finais_produto
    )
    
    # Se linguagem do produto é vazia, os AFDs são equivalentes
    return afd_produto.linguagem_vazia()


class GLC:
    """Classe para representar Gramática Livre de Contexto em FNC"""
    
    def __init__(self, variaveis, terminais, producoes, inicial):
        self.variaveis = variaveis
        self.terminais = terminais
        self.producoes = producoes  # dict: variavel -> lista de produções
        self.inicial = inicial
    
    def cyk(self, string):
        """Algoritmo CYK para verificar se string pertence à linguagem"""
        n = len(string)
        if n == 0:
            # Verifica se produção S -> ε existe
            return [] in self.producoes.get(self.inicial, [])
        
        # Inicializa tabela CYK
        # tabela[i][j] = conjunto de variáveis que derivam substring w[i:i+j+1]
        tabela = [[set() for _ in range(n)] for _ in range(n)]
        
        # Preenche primeira linha (substrings de tamanho 1)
        for i in range(n):
            for variavel, producoes in self.producoes.items():
                for producao in producoes:
                    if producao == [string[i]]:
                        tabela[i][0].add(variavel)
        
        # Preenche restante da tabela (substrings de tamanho 2 a n)
        for comprimento in range(2, n + 1):  # tamanho da substring
            for i in range(n - comprimento + 1):  # posição inicial
                j = comprimento - 1  # índice na tabela
                for k in range(comprimento - 1):  # ponto de divisão
                    # Verifica todas as combinações de variáveis
                    for variavel, producoes in self.producoes.items():
                        for producao in producoes:
                            if len(producao) == 2:
                                B, C = producao
                                if (B in tabela[i][k] and 
                                    C in tabela[i + k + 1][j - k - 1]):
                                    tabela[i][j].add(variavel)
        
        # Verifica se símbolo inicial está na célula que representa toda a string
        return self.inicial in tabela[0][n - 1]


# ===== EXEMPLOS DE USO =====

if __name__ == "__main__":
    print("=" * 60)
    print("EXEMPLO 1: Simulação de AFD")
    print("=" * 60)
    
    # AFD que aceita strings com número ímpar de 1s
    afd1 = AFD(
        estados={'q0', 'q1'},
        alfabeto={'0', '1'},
        transicoes={
            ('q0', '0'): 'q0',
            ('q0', '1'): 'q1',
            ('q1', '0'): 'q1',
            ('q1', '1'): 'q0'
        },
        inicial='q0',
        finais={'q1'}
    )
    
    testes = ['1', '11', '101', '1111', '01010']
    for teste in testes:
        resultado = afd1.simula(teste)
        print(f"String '{teste}': {'ACEITA' if resultado else 'REJEITA'}")
    
    print("\n" + "=" * 60)
    print("EXEMPLO 2: Linguagem Vazia")
    print("=" * 60)
    
    # AFD com linguagem vazia (estado final inalcançável)
    afd2 = AFD(
        estados={'q0', 'q1'},
        alfabeto={'a', 'b'},
        transicoes={
            ('q0', 'a'): 'q0',
            ('q0', 'b'): 'q0'
        },
        inicial='q0',
        finais={'q1'}
    )
    
    print(f"L(afd1) é vazia? {afd1.linguagem_vazia()}")
    print(f"L(afd2) é vazia? {afd2.linguagem_vazia()}")
    
    print("\n" + "=" * 60)
    print("EXEMPLO 3: Linguagem Finita")
    print("=" * 60)
    
    # AFD com linguagem infinita (tem ciclo)
    print(f"L(afd1) é finita? {afd1.linguagem_finita()}")
    
    # AFD com linguagem finita (sem ciclos úteis)
    afd3 = AFD(
        estados={'q0', 'q1', 'q2'},
        alfabeto={'a'},
        transicoes={
            ('q0', 'a'): 'q1',
            ('q1', 'a'): 'q2'
        },
        inicial='q0',
        finais={'q2'}
    )
    print(f"L(afd3) é finita? {afd3.linguagem_finita()}")
    
    print("\n" + "=" * 60)
    print("EXEMPLO 4: Algoritmo CYK")
    print("=" * 60)
    
    # GLC em FNC que gera {a^n b^n | n ≥ 1}
    glc = GLC(
        variaveis={'S', 'A', 'B'},
        terminais={'a', 'b'},
        producoes={
            'S': [['A', 'B'], ['a', 'b']],
            'A': [['a']],
            'B': [['b']]
        },
        inicial='S'
    )
    
    strings_teste = ['ab', 'aabb', 'aaabbb', 'abb', 'aab']
    for string in strings_teste:
        resultado = glc.cyk(string)
        print(f"String '{string}': {'PERTENCE' if resultado else 'NÃO PERTENCE'}")
    
    print("\n" + "=" * 60)
    print("EXEMPLO 5: Equivalência de AFDs")
    print("=" * 60)
    
    # Dois AFDs que aceitam a mesma linguagem (strings com número ímpar de 1s)
    afd4 = AFD(
        estados={'p0', 'p1'},
        alfabeto={'0', '1'},
        transicoes={
            ('p0', '0'): 'p0',
            ('p0', '1'): 'p1',
            ('p1', '0'): 'p1',
            ('p1', '1'): 'p0'
        },
        inicial='p0',
        finais={'p1'}
    )
    
    print(f"afd1 e afd4 são equivalentes? {equivalencia_afd(afd1, afd4)}")
    print(f"afd1 e afd3 são equivalentes? {equivalencia_afd(afd1, afd3)}")

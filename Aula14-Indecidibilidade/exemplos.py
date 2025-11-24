# -*- coding: utf-8 -*-
# Exemplos de Implementação - Aula 14: Indecidibilidade e Redução

"""
IMPORTANTE: Estes exemplos sao SIMULACOES e DEMONSTRACOES educacionais.
Não é possível implementar verdadeiros decisores para problemas indecidíveis!

Os exemplos mostram:
1. Propriedades DECIDÍVEIS de MTs (que podemos verificar)
2. SIMULAÇÕES de reduções (para fins didáticos)
3. Verificadores PARCIAIS (que funcionam apenas para casos limitados)
"""

class MaquinaDeTuring:
    """Representação simplificada de uma Máquina de Turing"""
    
    def __init__(self, estados, alfabeto_entrada, alfabeto_fita, 
                 transicoes, inicial, aceita, rejeita):
        self.estados = estados
        self.alfabeto_entrada = alfabeto_entrada
        self.alfabeto_fita = alfabeto_fita  # inclui símbolo branco
        self.transicoes = transicoes  # dict: (estado, simbolo) -> (novo_estado, escreve, direcao)
        self.inicial = inicial
        self.aceita = aceita
        self.rejeita = rejeita
    
    def simula(self, input_str, max_steps=1000):
        """
        Simula a MT por no máximo max_steps passos
        
        ATENÇÃO: Esta função NÃO decide A_TM!
        Ela pode entrar em loop infinito ou não terminar em max_steps.
        """
        # Inicializa fita
        fita = list(input_str) + ['_']  # '_' é o símbolo branco
        posicao = 0
        estado = self.inicial
        passos = 0
        
        while passos < max_steps:
            # Verifica estados de parada
            if estado == self.aceita:
                return 'aceita'
            if estado == self.rejeita:
                return 'rejeita'
            
            # Expande fita se necessário
            if posicao < 0:
                fita = ['_'] + fita
                posicao = 0
            if posicao >= len(fita):
                fita.append('_')
            
            # Lê símbolo atual
            simbolo_atual = fita[posicao]
            
            # Busca transição
            chave = (estado, simbolo_atual)
            if chave not in self.transicoes:
                return 'rejeita'  # Sem transição = rejeita
            
            novo_estado, escreve, direcao = self.transicoes[chave]
            
            # Aplica transição
            fita[posicao] = escreve
            estado = novo_estado
            
            if direcao == 'D':
                posicao += 1
            elif direcao == 'E':
                posicao -= 1
            # 'P' = parado (não move)
            
            passos += 1
        
        return 'timeout'  # Não terminou em max_steps


# ===== EXEMPLOS DE PROPRIEDADES DECIDÍVEIS =====

def conta_estados(mt):
    """
    DECIDÍVEL: Conta o número de estados da MT
    Esta é uma propriedade da DESCRIÇÃO da MT, não da linguagem
    """
    return len(mt.estados)


def tem_transicao_especifica(mt, origem, simbolo, destino):
    """
    DECIDÍVEL: Verifica se existe transição específica
    Propriedade da descrição, não da linguagem
    """
    chave = (origem, simbolo)
    if chave in mt.transicoes:
        novo_estado, _, _ = mt.transicoes[chave]
        return novo_estado == destino
    return False


def usa_simbolo(mt, simbolo):
    """
    DECIDÍVEL: Verifica se alguma transição usa determinado símbolo
    Propriedade da descrição
    """
    for (_, sim), (_, escr, _) in mt.transicoes.items():
        if sim == simbolo or escr == simbolo:
            return True
    return False


def estados_alcancaveis(mt):
    """
    DECIDÍVEL: Retorna conjunto de estados alcançáveis a partir do inicial
    Propriedade da descrição
    """
    alcancaveis = {mt.inicial}
    fila = [mt.inicial]
    visitados = {mt.inicial}
    
    while fila:
        estado = fila.pop(0)
        for (orig, _), (dest, _, _) in mt.transicoes.items():
            if orig == estado and dest not in visitados:
                visitados.add(dest)
                alcancaveis.add(dest)
                fila.append(dest)
    
    return alcancaveis


# ===== SIMULAÇÕES DE REDUÇÕES (EDUCACIONAL) =====

class ConstrutorMaquina:
    """Classe auxiliar para construir MTs que demonstram reduções"""
    
    @staticmethod
    def constroi_M_linha_para_E_TM(M, w):
        """
        Demonstra a construção de M' para redução A_TM <=_m E_TM
        
        M' funciona assim:
        - Em input x:
          - Se x != w, rejeita
          - Se x == w, simula M em w
        
        Propriedade: L(M') = {w} se M aceita w, senao L(M') = vazio
        """
        descricao = f"""
        M' construída para redução A_TM <=_m E_TM:
        
        Input original: M = {M}, w = "{w}"
        
        M' funciona assim:
        1. Em qualquer input x:
        2. Compara x com w
        3. Se x != "{w}", rejeita imediatamente
        4. Se x == "{w}", simula M em "{w}"
        5. Aceita se e somente se M aceita "{w}"
        
        Análise:
        - Se M aceita "{w}": L(M') = {{"{w}"}} (nao vazio)
        - Se M nao aceita "{w}": L(M') = vazio
        
        Portanto:
        - M aceita w <=> L(M') != vazio
        - M nao aceita w <=> L(M') = vazio
        
        Se E_TM fosse decidivel, poderiamos decidir A_TM!
        """
        return descricao
    
    @staticmethod
    def constroi_M_linha_para_REGULAR_TM(M, w):
        """
        Demonstra construção de M' para redução A_TM <=_m REGULAR_TM
        
        M' aceita:
        - 0^n 1^n se M nao aceita w (nao regular)
        - Sigma* se M aceita w (regular)
        """
        descricao = f"""
        M' construída para redução A_TM <=_m REGULAR_TM:
        
        Input original: M = {M}, w = "{w}"
        
        M' funciona assim:
        1. Em input x:
        2. Se x tem forma 0^n 1^n para algum n, simula M em "{w}"
        3. Se M aceita "{w}", aceita x
        4. Se M rejeita "{w}", aceita x
        5. Se x não tem forma 0^n 1^n:
        6.   Simula M em "{w}"
        7.   Se M aceita "{w}", aceita x
        8.   Se M rejeita "{w}", rejeita x
        
        Análise:
        - Se M aceita "{w}": L(M') = Sigma* (REGULAR)
        - Se M nao aceita "{w}": L(M') = {{0^n 1^n | n >= 0}} (NAO REGULAR)
        
        Portanto:
        - M aceita w <=> L(M') eh regular
        - M nao aceita w <=> L(M') nao eh regular
        
        Se REGULAR_TM fosse decidivel, poderiamos decidir A_TM!
        """
        return descricao


# ===== PROBLEMA DA CORRESPONDÊNCIA DE POST =====

def verifica_solucao_pcp(pares, indices):
    """
    Verifica se uma sequência de índices é solução para PCP
    
    pares: lista de tuplas (top, bottom)
    indices: lista de índices (começando em 0)
    
    Retorna: True se é solução válida
    """
    if not indices:
        return False
    
    top = ''.join(pares[i][0] for i in indices)
    bottom = ''.join(pares[i][1] for i in indices)
    
    return top == bottom


def busca_solucao_pcp_limitada(pares, max_length=8):
    """
    Busca solução para PCP com força bruta (limitada)
    
    ATENÇÃO: Esta função NÃO decide PCP!
    PCP é indecidível. Esta função apenas busca soluções
    até certo comprimento.
    
    Retorna: lista de índices se encontrar solução, None caso contrário
    """
    from itertools import product
    
    n = len(pares)
    
    # Tenta sequências de tamanho 1 até max_length
    for comprimento in range(1, max_length + 1):
        # Gera todas as sequências possíveis
        for sequencia in product(range(n), repeat=comprimento):
            if verifica_solucao_pcp(pares, sequencia):
                return list(sequencia)
    
    return None


# ===== EXEMPLOS DE USO =====

if __name__ == "__main__":
    print("=" * 70)
    print("EXEMPLOS - AULA 14: INDECIDIBILIDADE E REDUÇÃO")
    print("=" * 70)
    
    # ===== EXEMPLO 1: Propriedades Decidíveis =====
    print("\n" + "=" * 70)
    print("EXEMPLO 1: PROPRIEDADES DECIDÍVEIS DE MTs")
    print("=" * 70)
    
    # MT que aceita strings que começam com '1'
    mt1 = MaquinaDeTuring(
        estados={'q0', 'q1', 'q_aceita', 'q_rejeita'},
        alfabeto_entrada={'0', '1'},
        alfabeto_fita={'0', '1', '_'},
        transicoes={
            ('q0', '1'): ('q_aceita', '1', 'D'),
            ('q0', '0'): ('q_rejeita', '0', 'D'),
            ('q0', '_'): ('q_rejeita', '_', 'D'),
        },
        inicial='q0',
        aceita='q_aceita',
        rejeita='q_rejeita'
    )
    
    print(f"Número de estados: {conta_estados(mt1)}")
    print(f"Usa símbolo '1': {usa_simbolo(mt1, '1')}")
    print(f"Usa símbolo 'a': {usa_simbolo(mt1, 'a')}")
    print(f"Tem transição (q0, '1') -> q_aceita: {tem_transicao_especifica(mt1, 'q0', '1', 'q_aceita')}")
    print(f"Estados alcançáveis: {estados_alcancaveis(mt1)}")
    
    # ===== EXEMPLO 2: Simulação de MT =====
    print("\n" + "=" * 70)
    print("EXEMPLO 2: SIMULAÇÃO DE MT (NÃO DECIDE A_TM!)")
    print("=" * 70)
    
    testes = ['1', '0', '11', '01']
    for teste in testes:
        resultado = mt1.simula(teste, max_steps=100)
        print(f"MT1 em '{teste}': {resultado}")
    
    # ===== EXEMPLO 3: Demonstração de Redução A_TM <=_m E_TM =====
    print("\n" + "=" * 70)
    print("EXEMPLO 3: REDUCAO A_TM <=_m E_TM")
    print("=" * 70)
    
    descricao_M_linha = ConstrutorMaquina.constroi_M_linha_para_E_TM("M1", "101")
    print(descricao_M_linha)
    
    # ===== EXEMPLO 4: Demonstração de Redução A_TM <=_m REGULAR_TM =====
    print("\n" + "=" * 70)
    print("EXEMPLO 4: REDUCAO A_TM <=_m REGULAR_TM")
    print("=" * 70)
    
    descricao_regular = ConstrutorMaquina.constroi_M_linha_para_REGULAR_TM("M1", "abc")
    print(descricao_regular)
    
    # ===== EXEMPLO 5: Problema da Correspondência de Post =====
    print("\n" + "=" * 70)
    print("EXEMPLO 5: PROBLEMA DA CORRESPONDÊNCIA DE POST")
    print("=" * 70)
    
    # Exemplo com solução conhecida
    pares1 = [
        ('b', 'ca'),
        ('a', 'ab'),
        ('ca', 'a'),
        ('abc', 'c')
    ]
    
    print("Pares:")
    for i, (t, b) in enumerate(pares1):
        print(f"  {i}: ({t}, {b})")
    
    # Testa uma solução conhecida
    solucao_teste = [0, 2, 1, 0]
    print(f"\nTestando sequência {solucao_teste}:")
    top = ''.join(pares1[i][0] for i in solucao_teste)
    bot = ''.join(pares1[i][1] for i in solucao_teste)
    print(f"  Top: {top}")
    print(f"  Bot: {bot}")
    print(f"  É solução? {verifica_solucao_pcp(pares1, solucao_teste)}")
    
    # Busca solução automaticamente
    print("\nBuscando solução (máx. 6 elementos)...")
    solucao = busca_solucao_pcp_limitada(pares1, max_length=6)
    if solucao:
        print(f"Solução encontrada: {solucao}")
        top = ''.join(pares1[i][0] for i in solucao)
        bot = ''.join(pares1[i][1] for i in solucao)
        print(f"  Top: {top}")
        print(f"  Bot: {bot}")
    else:
        print("Nenhuma solução encontrada (até tamanho 6)")
    
    # Exemplo sem solução (pequena)
    print("\n" + "-" * 70)
    pares2 = [
        ('ab', 'a'),
        ('a', 'ba')
    ]
    
    print("Pares sem solução:")
    for i, (t, b) in enumerate(pares2):
        print(f"  {i}: ({t}, {b})")
    
    solucao2 = busca_solucao_pcp_limitada(pares2, max_length=6)
    print(f"Solução encontrada: {solucao2}")
    
    # ===== RESUMO FINAL =====
    print("\n" + "=" * 70)
    print("RESUMO IMPORTANTE")
    print("=" * 70)
    print("""
    1. Propriedades DECIDÍVEIS (sobre a descrição da MT):
       - Numero de estados
       - Existencia de transicoes especificas
       - Simbolos utilizados
       - Estados alcancaveis
    
    2. Propriedades INDECIDIVEIS (sobre a linguagem da MT):
       - L(M) eh vazia?
       - L(M) eh regular?
       - L(M) eh finita?
       - M aceita string w?
    
    3. NAO EH POSSIVEL implementar verdadeiros decisores para
       problemas indecidiveis!
    
    4. As simulacoes acima sao apenas para fins EDUCACIONAIS.
    """)

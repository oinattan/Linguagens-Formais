# -*- coding: utf-8 -*-
"""
LINGUAGENS FORMAIS E AUTOMATOS
Central de Projetos - Interface Grafica

Launcher centralizado para acessar todos os materiais e executar exemplos
das aulas 12, 14, 15 e 16.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import subprocess
import sys
import os
from pathlib import Path


class LinguagensFormaisLauncher:
    """Interface gráfica principal"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Linguagens Formais e Autômatos - Central de Projetos")
        self.root.geometry("1200x800")
        
        # Define o diretório base
        self.base_dir = Path(__file__).parent
        
        # Configura estilo
        self.setup_style()
        
        # Cria a interface
        self.create_widgets()
        
    def setup_style(self):
        """Configura o estilo visual"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Cores personalizadas
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), foreground='#2c3e50')
        style.configure('Subtitle.TLabel', font=('Arial', 12, 'bold'), foreground='#34495e')
        style.configure('Header.TFrame', background='#ecf0f1')
        style.configure('Content.TFrame', background='#ffffff')
        style.configure('Action.TButton', font=('Arial', 10), padding=10)
        
    def create_widgets(self):
        """Cria todos os widgets da interface"""
        
        # Header
        header_frame = ttk.Frame(self.root, style='Header.TFrame', padding=20)
        header_frame.pack(fill=tk.X)
        
        title = ttk.Label(
            header_frame,
            text="📚 Linguagens Formais e Autômatos",
            style='Title.TLabel'
        )
        title.pack()
        
        subtitle = ttk.Label(
            header_frame,
            text="Central de Projetos - Aulas 12, 14, 15 e 16",
            font=('Arial', 10)
        )
        subtitle.pack()
        
        # Container principal
        main_container = ttk.Frame(self.root, padding=10)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Painel esquerdo - Lista de aulas
        left_panel = ttk.Frame(main_container, width=300)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        
        ttk.Label(left_panel, text="Selecione uma Aula:", style='Subtitle.TLabel').pack(pady=(0, 10))
        
        # Lista de aulas
        self.aulas_listbox = tk.Listbox(
            left_panel,
            font=('Arial', 11),
            bg='#ecf0f1',
            selectmode=tk.SINGLE,
            height=15
        )
        self.aulas_listbox.pack(fill=tk.BOTH, expand=True)
        
        # Adiciona as aulas
        aulas = [
            "Aula 12 - Decidibilidade",
            "Aula 14 - Indecidibilidade",
            "Aula 15 - Church e Turing",
            "Aula 16 - Aplicações e Revisão"
        ]
        
        for aula in aulas:
            self.aulas_listbox.insert(tk.END, aula)
        
        self.aulas_listbox.bind('<<ListboxSelect>>', self.on_aula_select)
        
        # Painel direito - Detalhes e ações
        right_panel = ttk.Frame(main_container)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Área de informações
        info_frame = ttk.LabelFrame(right_panel, text="Informações da Aula", padding=10)
        info_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.info_text = scrolledtext.ScrolledText(
            info_frame,
            wrap=tk.WORD,
            font=('Consolas', 10),
            bg='#fafafa',
            height=15
        )
        self.info_text.pack(fill=tk.BOTH, expand=True)
        
        # Área de ações
        actions_frame = ttk.LabelFrame(right_panel, text="Ações Disponíveis", padding=10)
        actions_frame.pack(fill=tk.BOTH)
        
        # Botões de ação
        btn_frame = ttk.Frame(actions_frame)
        btn_frame.pack(fill=tk.X, pady=5)
        
        self.btn_readme = ttk.Button(
            btn_frame,
            text="📖 Abrir Material Teórico",
            style='Action.TButton',
            command=self.open_readme
        )
        self.btn_readme.pack(side=tk.LEFT, padx=5)
        
        self.btn_exercicios = ttk.Button(
            btn_frame,
            text="📝 Abrir Exercícios",
            style='Action.TButton',
            command=self.open_exercicios
        )
        self.btn_exercicios.pack(side=tk.LEFT, padx=5)
        
        self.btn_exemplos = ttk.Button(
            btn_frame,
            text="▶️ Executar Exemplos",
            style='Action.TButton',
            command=self.run_exemplos
        )
        self.btn_exemplos.pack(side=tk.LEFT, padx=5)
        
        # Área de saída
        output_frame = ttk.LabelFrame(right_panel, text="Saída da Execução", padding=10)
        output_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            font=('Consolas', 9),
            bg='#2c3e50',
            fg='#ecf0f1',
            height=12
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
        # Barra de status
        self.status_var = tk.StringVar(value="Pronto")
        status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Seleciona primeira aula por padrão
        self.aulas_listbox.selection_set(0)
        self.on_aula_select(None)
        
    def get_selected_aula_info(self):
        """Retorna informações da aula selecionada"""
        selection = self.aulas_listbox.curselection()
        if not selection:
            return None
        
        index = selection[0]
        aulas_info = {
            0: {
                'nome': 'Aula 12 - Decidibilidade',
                'pasta': 'Aula12-Decidibilidade',
                'descricao': '''
AULA 12: DECIDIBILIDADE E INDECIDIBILIDADE
Tema: Problemas Decidíveis

📚 Conteúdo:
• Conceitos fundamentais de decidibilidade
• Problemas decidíveis em Autômatos Finitos
• Problemas decidíveis em Gramáticas Livres de Contexto
• Algoritmo CYK
• Teoremas de fechamento

💻 Implementações:
• Simulador de AFD completo
• Verificador de linguagem vazia/finita
• Algoritmo de equivalência de AFDs
• Implementação do algoritmo CYK

🎯 Aplicações:
• Análise de autômatos
• Verificação de propriedades
• Parsing de linguagens livres de contexto
                '''.strip()
            },
            1: {
                'nome': 'Aula 14 - Indecidibilidade',
                'pasta': 'Aula14-Indecidibilidade',
                'descricao': '''
AULA 14: DECIDIBILIDADE E INDECIDIBILIDADE
Tema: Problemas Indecidíveis e Redução

📚 Conteúdo:
• Problema da Parada (Halting Problem)
• Técnicas de redução
• Teorema de Rice
• Problema da Correspondência de Post
• Hierarquia aritmética

💻 Implementações:
• Simulador de Máquina de Turing
• Demonstração de reduções
• Verificador de propriedades decidíveis
• Solver para PCP (limitado)

🎯 Aplicações:
• Análise de limites computacionais
• Provas de indecidibilidade
• Compreensão de problemas insolúveis
                '''.strip()
            },
            2: {
                'nome': 'Aula 15 - Teses de Church e Turing',
                'pasta': 'Aula15-Church-Turing',
                'descricao': '''
AULA 15: TESES DE CHURCH E TURING
Tema: Limites da Computação e Aspectos Históricos

📚 Conteúdo:
• Tese de Church-Turing
• Modelos equivalentes de computação
• Máquina Universal de Turing
• Cálculo Lambda
• História da computação
• Pioneiros: Turing, Church, Gödel

💻 Implementações:
• Máquina Universal de Turing
• Interpretador de Cálculo Lambda
• Verificador de Turing-completude
• Comparação de modelos

🎯 Aplicações:
• Fundamentos teóricos
• Filosofia da computação
• Limites fundamentais
                '''.strip()
            },
            3: {
                'nome': 'Aula 16 - Aplicações e Revisão',
                'pasta': 'Aula16-Aplicacoes-Revisao',
                'descricao': '''
AULA 16: APLICAÇÕES EM COMPILADORES E REVISÃO
Tema: Aplicações Práticas e Revisão Geral

📚 Conteúdo:
• Análise léxica (Lexer)
• Análise sintática (Parser)
• Análise semântica
• Arquitetura de compiladores
• Revisão completa da disciplina

💻 Implementações:
• Mini-compilador completo
• Analisador léxico com regex
• Parser recursivo descendente
• Interpretador de expressões
• Tabela de símbolos

🎯 Aplicações:
• Desenvolvimento de compiladores
• Processamento de linguagens
• Validação de entrada
• Expressões regulares práticas
                '''.strip()
            }
        }
        
        return aulas_info.get(index)
    
    def on_aula_select(self, event):
        """Callback quando uma aula é selecionada"""
        info = self.get_selected_aula_info()
        if info:
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(1.0, info['descricao'])
            self.status_var.set(f"Selecionado: {info['nome']}")
    
    def open_readme(self):
        """Abre o arquivo README.md da aula selecionada"""
        info = self.get_selected_aula_info()
        if not info:
            return
        
        readme_path = self.base_dir / info['pasta'] / 'README.md'
        
        if not readme_path.exists():
            messagebox.showerror("Erro", f"Arquivo não encontrado: {readme_path}")
            return
        
        try:
            # Abre com o editor padrão do sistema
            if sys.platform == 'win32':
                os.startfile(readme_path)
            elif sys.platform == 'darwin':
                subprocess.run(['open', readme_path])
            else:
                subprocess.run(['xdg-open', readme_path])
            
            self.status_var.set(f"Abrindo material teórico: {info['nome']}")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir arquivo: {e}")
    
    def open_exercicios(self):
        """Abre o arquivo de exercícios da aula selecionada"""
        info = self.get_selected_aula_info()
        if not info:
            return
        
        exercicios_path = self.base_dir / info['pasta'] / 'exercicios.md'
        
        if not exercicios_path.exists():
            messagebox.showerror("Erro", f"Arquivo não encontrado: {exercicios_path}")
            return
        
        try:
            if sys.platform == 'win32':
                os.startfile(exercicios_path)
            elif sys.platform == 'darwin':
                subprocess.run(['open', exercicios_path])
            else:
                subprocess.run(['xdg-open', exercicios_path])
            
            self.status_var.set(f"Abrindo exercícios: {info['nome']}")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir arquivo: {e}")
    
    def run_exemplos(self):
        """Executa o script de exemplos da aula selecionada"""
        info = self.get_selected_aula_info()
        if not info:
            return
        
        exemplos_path = self.base_dir / info['pasta'] / 'exemplos.py'
        
        if not exemplos_path.exists():
            messagebox.showerror("Erro", f"Arquivo não encontrado: {exemplos_path}")
            return
        
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, f"Executando: {info['nome']}\n")
        self.output_text.insert(tk.END, f"Arquivo: {exemplos_path}\n")
        self.output_text.insert(tk.END, "=" * 70 + "\n\n")
        self.status_var.set("Executando...")
        self.root.update()
        
        try:
            # Executa o script Python
            result = subprocess.run(
                [sys.executable, str(exemplos_path)],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            # Mostra a saída
            if result.stdout:
                self.output_text.insert(tk.END, result.stdout)
            if result.stderr:
                self.output_text.insert(tk.END, "\n--- ERROS ---\n")
                self.output_text.insert(tk.END, result.stderr)
            
            self.status_var.set("Execução concluída")
            
        except subprocess.TimeoutExpired:
            self.output_text.insert(tk.END, "\n⏱ TIMEOUT: Execução demorou mais de 30 segundos\n")
            self.status_var.set("Timeout na execução")
        except Exception as e:
            self.output_text.insert(tk.END, f"\n❌ ERRO: {e}\n")
            self.status_var.set("Erro na execução")
        
        # Scroll para o topo
        self.output_text.see(1.0)


def main():
    """Função principal"""
    root = tk.Tk()
    app = LinguagensFormaisLauncher(root)
    
    # Centraliza a janela
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()

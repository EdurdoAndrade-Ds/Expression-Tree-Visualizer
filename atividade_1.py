"""
Atividade 1 - Estruturas de Dados: Árvore de Expressão
Autor: <Seu Nome>
Descrição: Construção e visualização de árvores de expressão aritmética (fixa e randômica).
Requisitos: Instale a biblioteca graphviz com 'pip install graphviz' se necessário.
"""

import random
from graphviz import Digraph

# Classe para representar um nó da árvore de expressão
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

# Função para construir a árvore da expressão fixa: (((7 + 3) * (5 - 2)) / (10 * 20))
def build_fixed_tree():
    # Nós folhas
    n7 = Node('7')
    n3 = Node('3')
    n5 = Node('5')
    n2 = Node('2')
    n10 = Node('10')
    n20 = Node('20')
    # Nós internos
    plus = Node('+', n7, n3)
    minus = Node('-', n5, n2)
    mult1 = Node('*', plus, minus)
    mult2 = Node('*', n10, n20)
    root = Node('/', mult1, mult2)
    return root

# Função para visualizar a árvore usando graphviz
def visualize_tree(root, filename):
    dot = Digraph()
    def add_nodes_edges(node):
        if node:
            dot.node(str(id(node)), node.value)
            if node.left:
                dot.edge(str(id(node)), str(id(node.left)))
                add_nodes_edges(node.left)
            if node.right:
                dot.edge(str(id(node)), str(id(node.right)))
                add_nodes_edges(node.right)
    add_nodes_edges(root)
    dot.render(filename, view=True, format='png')

# Função para gerar expressão aritmética aleatória e construir a árvore
def random_expression_tree():
    operators = ['+', '-', '*', '/']
    operands = [str(random.randint(1, 20)) for _ in range(3)]
    op1 = random.choice(operators)
    op2 = random.choice(operators)
    # Estrutura: (a op1 b) op2 c
    left = Node(op1, Node(operands[0]), Node(operands[1]))
    root = Node(op2, left, Node(operands[2]))
    expr = f"(({operands[0]} {op1} {operands[1]}) {op2} {operands[2]})"
    return root, expr

if __name__ == "__main__":
    # Árvore fixa
    fixed_root = build_fixed_tree()
    print("Expressão fixa: (((7 + 3) * (5 - 2)) / (10 * 20))")
    visualize_tree(fixed_root, 'arvore_fixa')
    print("Imagem da árvore fixa gerada: arvore_fixa.png")

    # Árvore randômica
    rand_root, rand_expr = random_expression_tree()
    print(f"Expressão randômica gerada: {rand_expr}")
    visualize_tree(rand_root, 'arvore_randomica')
    print("Imagem da árvore randômica gerada: arvore_randomica.png")

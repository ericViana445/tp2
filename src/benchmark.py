import time

from avl_tree import AVLTree
from red_black_tree import RedBlackTree


TREE_LABELS = {
    "avl": "AVL",
    "rb": "Vermelho-Preto",
}


def create_tree(tree_type):
    if tree_type == "avl":
        return AVLTree()
    if tree_type == "rb":
        return RedBlackTree()
    raise ValueError("Tipo de arvore invalido.")


def milliseconds(start, end):
    return (end - start) * 1000


def fill_tree(tree_type, sequence):
    tree = create_tree(tree_type)
    for value in sequence:
        tree.insert(value)
    return tree


def run_experiment(tree_type, n, repetition, sequence):
    label = TREE_LABELS[tree_type]
    existing_value = 89
    missing_value = n + 1
    rows = []

    tree = create_tree(tree_type)
    start = time.perf_counter()
    for value in sequence:
        tree.insert(value)
    end = time.perf_counter()
    rows.append(_row(label, n, repetition, "insercao", "todos", milliseconds(start, end)))

    start = time.perf_counter()
    tree.search(existing_value)
    end = time.perf_counter()
    rows.append(_row(label, n, repetition, "busca", "existente", milliseconds(start, end)))

    start = time.perf_counter()
    tree.search(missing_value)
    end = time.perf_counter()
    rows.append(_row(label, n, repetition, "busca", "inexistente", milliseconds(start, end)))

    removal_tree = fill_tree(tree_type, sequence)
    start = time.perf_counter()
    removal_tree.remove(existing_value)
    end = time.perf_counter()
    rows.append(_row(label, n, repetition, "remocao", "existente", milliseconds(start, end)))

    start = time.perf_counter()
    removal_tree.remove(missing_value)
    end = time.perf_counter()
    rows.append(_row(label, n, repetition, "remocao", "inexistente", milliseconds(start, end)))

    return rows


def _row(tree_label, n, repetition, operation, element_type, time_ms):
    return {
        "arvore": tree_label,
        "n": n,
        "repeticao": repetition,
        "operacao": operation,
        "tipo_elemento": element_type,
        "tempo_ms": f"{time_ms:.6f}",
    }

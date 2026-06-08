import argparse
import sys

from benchmark import TREE_LABELS, run_experiment
from plot_results import generate_all_graphs
from utils import (
    DETAIL_FILE,
    SUMMARY_FILE,
    append_detail_rows,
    build_summary,
    generate_random_sequence,
    validate_positive_int,
    write_detail_header,
)


FULL_N_VALUES = [1000, 10000, 100000, 1000000, 10000000]
FAST_N_VALUES = [1000, 10000]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Benchmark empirico de arvores AVL e Vermelho-Preto."
    )
    parser.add_argument("--arvore", choices=["avl", "rb"], help="Arvore a executar.")
    parser.add_argument("--n", type=int, help="Quantidade de elementos.")
    parser.add_argument("--repeticoes", type=int, default=50, help="Numero de repeticoes.")
    parser.add_argument("--todos", action="store_true", help="Executa todos os testes do enunciado.")
    parser.add_argument("--rapido", action="store_true", help="Executa uma versao reduzida para teste local.")
    parser.add_argument(
        "--acrescentar",
        action="store_true",
        help="Acrescenta resultados ao CSV detalhado em vez de sobrescrever.",
    )
    return parser.parse_args()


def validate_args(args):
    selected_modes = sum(bool(value) for value in [args.todos, args.rapido, args.arvore])
    if selected_modes != 1:
        raise ValueError("Use exatamente uma opcao: --todos, --rapido ou --arvore.")

    if args.arvore and args.n is None:
        raise ValueError("Ao usar --arvore, informe tambem --n.")

    if args.n is not None:
        validate_positive_int(args.n, "n")
    validate_positive_int(args.repeticoes, "repeticoes")


def main():
    args = parse_args()
    try:
        validate_args(args)
    except ValueError as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1

    if not args.acrescentar:
        write_detail_header()

    if args.rapido:
        tree_types = ["avl", "rb"]
        n_values = FAST_N_VALUES
        repetitions = 3
    elif args.todos:
        tree_types = ["avl", "rb"]
        n_values = FULL_N_VALUES
        repetitions = args.repeticoes
    else:
        tree_types = [args.arvore]
        n_values = [args.n]
        repetitions = args.repeticoes

    print("Iniciando experimentos.")
    print(f"Arvores: {', '.join(TREE_LABELS[item] for item in tree_types)}")
    print(f"Valores de n: {n_values}")
    print(f"Repeticoes: {repetitions}")

    for n in n_values:
        for repetition in range(1, repetitions + 1):
            print(f"Gerando ordem aleatoria: n={n}, repeticao={repetition}")
            sequence = generate_random_sequence(n)

            for tree_type in tree_types:
                print(f"Executando {TREE_LABELS[tree_type]}: n={n}, repeticao={repetition}")
                rows = run_experiment(tree_type, n, repetition, sequence)
                append_detail_rows(rows)

    build_summary()
    generate_all_graphs()
    print("Experimentos finalizados.")
    print(f"CSV detalhado: {DETAIL_FILE}")
    print(f"CSV resumido: {SUMMARY_FILE}")
    print("Graficos gerados na pasta graficos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

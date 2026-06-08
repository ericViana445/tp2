import csv
import os
import random
from statistics import mean, stdev


PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RESULTS_DIR = os.path.join(PROJECT_ROOT, "resultados")
GRAPHS_DIR = os.path.join(PROJECT_ROOT, "graficos")
DETAIL_FILE = os.path.join(RESULTS_DIR, "resultados_detalhados.csv")
SUMMARY_FILE = os.path.join(RESULTS_DIR, "resultados_resumidos.csv")

DETAIL_FIELDS = ["arvore", "n", "repeticao", "operacao", "tipo_elemento", "tempo_ms"]
SUMMARY_FIELDS = [
    "arvore",
    "n",
    "operacao",
    "tipo_elemento",
    "media_ms",
    "desvio_padrao_ms",
    "min_ms",
    "max_ms",
]


def ensure_directories():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    os.makedirs(GRAPHS_DIR, exist_ok=True)


def generate_random_sequence(n):
    values = list(range(1, n + 1))
    random.shuffle(values)
    return values


def write_detail_header(path=DETAIL_FILE):
    ensure_directories()
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=DETAIL_FIELDS)
        writer.writeheader()


def append_detail_rows(rows, path=DETAIL_FILE):
    ensure_directories()
    file_exists = os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=DETAIL_FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerows(rows)


def build_summary(detail_path=DETAIL_FILE, summary_path=SUMMARY_FILE):
    groups = {}
    with open(detail_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            key = (row["arvore"], row["n"], row["operacao"], row["tipo_elemento"])
            groups.setdefault(key, []).append(float(row["tempo_ms"]))

    rows = []
    for key in sorted(groups, key=lambda item: (item[1], item[0], item[2], item[3])):
        values = groups[key]
        rows.append(
            {
                "arvore": key[0],
                "n": key[1],
                "operacao": key[2],
                "tipo_elemento": key[3],
                "media_ms": f"{mean(values):.6f}",
                "desvio_padrao_ms": f"{stdev(values):.6f}" if len(values) > 1 else "0.000000",
                "min_ms": f"{min(values):.6f}",
                "max_ms": f"{max(values):.6f}",
            }
        )

    with open(summary_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=SUMMARY_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def validate_positive_int(value, name):
    if value <= 0:
        raise ValueError(f"{name} deve ser um inteiro positivo.")

import csv
import os

from utils import GRAPHS_DIR, SUMMARY_FILE, ensure_directories


def read_summary(summary_path=SUMMARY_FILE):
    rows = []
    if not os.path.exists(summary_path):
        return rows

    with open(summary_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["n"] = int(row["n"])
            row["media_ms"] = float(row["media_ms"])
            rows.append(row)
    return rows


def generate_all_graphs(summary_path=SUMMARY_FILE):
    ensure_directories()
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError as error:
        raise RuntimeError(
            "matplotlib nao esta instalado. Execute: pip install -r requirements.txt"
        ) from error

    rows = read_summary(summary_path)
    if not rows:
        print("Nenhum resultado encontrado para gerar graficos.")
        return

    _plot_operation(
        plt,
        rows,
        operation="busca",
        title="Grafico 01 - Busca de elemento existente e inexistente",
        output="busca.png",
    )
    _plot_operation(
        plt,
        rows,
        operation="remocao",
        title="Grafico 02 - Remocao de elemento existente e inexistente",
        output="remocao.png",
    )
    _plot_operation(
        plt,
        rows,
        operation="insercao",
        title="Grafico 03 - Insercao de elementos",
        output="insercao.png",
    )


def _plot_operation(plt, rows, operation, title, output):
    operation_rows = [row for row in rows if row["operacao"] == operation]
    series = {}
    for row in operation_rows:
        label = row["arvore"]
        if operation != "insercao":
            label = f"{label} - {row['tipo_elemento']}"
        series.setdefault(label, []).append((row["n"], row["media_ms"]))

    plt.figure(figsize=(10, 6))
    for label, values in sorted(series.items()):
        values.sort(key=lambda item: item[0])
        x_values = [item[0] for item in values]
        y_values = [item[1] for item in values]
        plt.plot(x_values, y_values, marker="o", linewidth=2, label=label)

    plt.xscale("log")
    plt.xlabel("Valor de n")
    plt.ylabel("Tempo medio (ms)")
    plt.title(title)
    plt.grid(True, which="both", linestyle="--", alpha=0.35)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPHS_DIR, output), dpi=150)
    plt.close()

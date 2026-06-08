import csv
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent.parent
SUMMARY_CSV = ROOT / "resultados" / "resultados_resumidos.csv"
DETAIL_CSV = ROOT / "resultados" / "resultados_detalhados.csv"
GRAPHS_DIR = ROOT / "graficos"
OUTPUT = ROOT / "relatorio_tp2_eric_viana.docx"

BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
GRAY = RGBColor(90, 90, 90)
LIGHT_GRAY = "F2F4F7"


def set_run_font(run, size=11, bold=False, italic=False, color=None):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    tc_pr.append(shading)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in {"top": top, "start": start, "bottom": bottom, "end": end}.items():
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def add_page_field(paragraph):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)


def add_header(section):
    header = section.header
    paragraph = header.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run("TP2 - Avaliacao empirica de arvores binarias Pagina ")
    set_run_font(run, size=9, color=GRAY)
    add_page_field(paragraph)


def add_footer(section):
    footer = section.footer
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run("Projeto e Analise de Algoritmos - TP2")
    set_run_font(run, size=9, color=GRAY)


def configure_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.49)
    section.footer_distance = Inches(0.49)
    add_header(section)
    add_footer(section)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.10

    for style_name, size, color, before, after in [
        ("Heading 1", 16, BLUE, 16, 8),
        ("Heading 2", 13, BLUE, 12, 6),
        ("Heading 3", 12, DARK_BLUE, 8, 4),
    ]:
        style = styles[style_name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.font.size = Pt(size)
        style.font.color.rgb = color
        style.font.bold = True
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)


def add_paragraph(doc, text="", bold=False, italic=False, size=11, color=None, align=None, after=6):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(after)
    if align is not None:
        paragraph.alignment = align
    run = paragraph.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic, color=color)
    return paragraph


def add_section_title(doc, title):
    doc.add_heading(title, level=1)


def add_subtitle(doc, title):
    doc.add_heading(title, level=2)


def add_bullets(doc, items):
    for item in items:
        paragraph = doc.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.space_after = Pt(4)
        run = paragraph.add_run(item)
        set_run_font(run)


def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = False

    header_cells = table.rows[0].cells
    for index, header in enumerate(headers):
        cell = header_cells[index]
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_shading(cell, LIGHT_GRAY)
        set_cell_margins(cell)
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(header)
        set_run_font(run, size=9.5, bold=True)
        if widths:
            cell.width = Inches(widths[index])

    for row in rows:
        cells = table.add_row().cells
        for index, value in enumerate(row):
            cell = cells[index]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell)
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(0)
            if index > 0 and _looks_numeric(str(value)):
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = paragraph.add_run(str(value))
            set_run_font(run, size=9.2)
            if widths:
                cell.width = Inches(widths[index])
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return table


def _looks_numeric(value):
    cleaned = value.replace(".", "").replace(",", "").replace("-", "")
    return cleaned.isdigit()


def read_summary():
    with open(SUMMARY_CSV, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def read_execution_info():
    ns = set()
    reps = set()
    with open(DETAIL_CSV, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            ns.add(int(row["n"]))
            reps.add(int(row["repeticao"]))
    return sorted(ns), max(reps) if reps else 0


def fmt_n(value):
    return f"{int(value):,}".replace(",", ".")


def result_rows(summary, operation, element_type=None):
    rows = []
    for item in summary:
        if item["operacao"] != operation:
            continue
        if element_type and item["tipo_elemento"] != element_type:
            continue
        base = [
            item["arvore"],
            fmt_n(item["n"]),
        ]
        if operation != "insercao":
            base.append(item["tipo_elemento"].capitalize())
        base.extend(
            [
                item["media_ms"],
                item["desvio_padrao_ms"],
                item["min_ms"],
                item["max_ms"],
            ]
        )
        rows.append(base)
    return rows


def add_cover(doc, ns, repetitions):
    add_paragraph(doc, "", after=42)
    add_paragraph(
        doc,
        "Trabalho Pratico TP2",
        bold=True,
        size=18,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        after=10,
    )
    add_paragraph(
        doc,
        "Escola Superior de Tecnologia - EST",
        size=12,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        after=8,
    )
    add_paragraph(
        doc,
        "Avaliacao empirica de desempenho das arvores AVL e Vermelho-Preto",
        size=13,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        after=34,
    )

    metadata = [
        ("Projeto", "PAA-TP2-Eric Anderson Ferreira Viana"),
        ("Linguagem", "Python 3"),
        ("Entrada testada", f"{', '.join(fmt_n(n) for n in ns)} inteiros sem repeticao"),
        ("Repeticoes", str(repetitions)),
        ("Aluno", "Eric Anderson Ferreira Viana"),
        ("Disciplina", "Projeto e Analise de Algoritmos"),
        ("Professor", "Marcio Palheta Piedade, D.Sc."),
        ("Entrega", "07/06/2026"),
    ]
    add_table(doc, ["Item", "Descricao"], metadata, widths=[1.75, 4.75])
    doc.add_page_break()


def add_body(doc, summary, ns, repetitions):
    add_section_title(doc, "1. Objetivo")
    add_paragraph(
        doc,
        "Este relatorio apresenta a implementacao e a avaliacao empirica de duas arvores binarias balanceadas: AVL e Vermelho-Preto. O foco foi medir tempos de insercao, busca e remocao para entradas aleatorias de inteiros sem repeticao.",
    )

    add_section_title(doc, "2. Estrutura do projeto")
    add_table(
        doc,
        ["Arquivo ou pasta", "Funcao"],
        [
            ("src/main.py", "Le argumentos de linha de comando, executa experimentos e gera saidas."),
            ("src/avl_tree.py", "Implementacao manual da Arvore AVL."),
            ("src/red_black_tree.py", "Implementacao manual da Arvore Vermelho-Preto."),
            ("src/benchmark.py", "Mede insercao, busca e remocao com time.perf_counter()."),
            ("src/utils.py", "Gera sequencias aleatorias, escreve CSVs e calcula resumo estatistico."),
            ("src/plot_results.py", "Gera os graficos comparativos a partir do CSV resumido."),
            ("resultados/", "Arquivos CSV detalhado e resumido."),
            ("graficos/", "Graficos de busca, remocao e insercao."),
            ("manual.md", "Instrucoes de instalacao e execucao por linha de comando."),
            ("relatorio.md", "Versao Markdown do relatorio."),
        ],
        widths=[2.2, 4.3],
    )

    add_section_title(doc, "3. Como executar")
    add_table(
        doc,
        ["Acao", "Comando"],
        [
            ("Instalar dependencias", "pip install -r requirements.txt"),
            ("Executar teste rapido", "python3 src/main.py --rapido"),
            ("Executar todos os testes", "python3 src/main.py --todos"),
            ("Executar AVL", "python3 src/main.py --arvore avl --n 10000 --repeticoes 50"),
            ("Executar Vermelho-Preto", "python3 src/main.py --arvore rb --n 10000 --repeticoes 50"),
        ],
        widths=[2.0, 4.5],
    )

    add_section_title(doc, "4. Arvores avaliadas")
    add_subtitle(doc, "AVL")
    add_paragraph(
        doc,
        "A Arvore AVL mantem o balanceamento por meio das alturas dos nos. Apos insercoes e remocoes, o fator de balanceamento e verificado e rotacoes simples ou duplas sao aplicadas quando necessario.",
    )
    add_subtitle(doc, "Vermelho-Preto")
    add_paragraph(
        doc,
        "A Arvore Vermelho-Preto utiliza cores nos nos para preservar propriedades de balanceamento. Depois de insercoes e remocoes, o algoritmo corrige cores e executa rotacoes para manter a estrutura equilibrada.",
    )

    add_section_title(doc, "5. Metodologia experimental")
    add_paragraph(
        doc,
        "Para cada valor de n, foram gerados os inteiros de 1 ate n e a ordem foi embaralhada com random.shuffle(). A geracao da lista aleatoria ocorreu antes da medicao de insercao. Quando as duas arvores foram executadas juntas, ambas receberam a mesma sequencia em cada repeticao.",
    )
    add_table(
        doc,
        ["Item", "Valor"],
        [
            ("Valores de n executados neste ambiente", ", ".join(fmt_n(n) for n in ns)),
            ("Repeticoes executadas", repetitions),
            ("Elemento existente", "89"),
            ("Elemento inexistente", "n + 1"),
            ("Medida principal", "Tempo em milissegundos"),
            ("Temporizador", "time.perf_counter()"),
        ],
        widths=[2.6, 3.9],
    )

    add_section_title(doc, "6. Resultados consolidados")
    add_subtitle(doc, "Insercao")
    add_table(
        doc,
        ["Arvore", "n", "Media (ms)", "Desvio (ms)", "Min. (ms)", "Max. (ms)"],
        result_rows(summary, "insercao"),
        widths=[1.4, 0.85, 1.2, 1.15, 1.0, 1.0],
    )
    add_subtitle(doc, "Busca")
    add_table(
        doc,
        ["Arvore", "n", "Tipo", "Media (ms)", "Desvio (ms)", "Min. (ms)", "Max. (ms)"],
        result_rows(summary, "busca"),
        widths=[1.25, 0.75, 1.0, 1.05, 1.05, 0.85, 0.85],
    )
    add_subtitle(doc, "Remocao")
    add_table(
        doc,
        ["Arvore", "n", "Tipo", "Media (ms)", "Desvio (ms)", "Min. (ms)", "Max. (ms)"],
        result_rows(summary, "remocao"),
        widths=[1.25, 0.75, 1.0, 1.05, 1.05, 0.85, 0.85],
    )

    add_section_title(doc, "7. Graficos comparativos")
    for title, filename in [
        ("Grafico/Tabela 01 - Busca de elemento existente e inexistente", "busca.png"),
        ("Grafico/Tabela 02 - Remocao de elemento existente e inexistente", "remocao.png"),
        ("Grafico/Tabela 03 - Insercao de elementos", "insercao.png"),
    ]:
        add_paragraph(doc, title, bold=True, after=4)
        doc.add_picture(str(GRAPHS_DIR / filename), width=Inches(6.15))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_paragraph(doc, "", after=8)

    add_section_title(doc, "8. Analise dos resultados")
    add_paragraph(
        doc,
        "Na execucao rapida, a Arvore Vermelho-Preto apresentou menor tempo medio de insercao para n = 1.000 e n = 10.000. Esse resultado e coerente com a caracteristica da estrutura, que tende a realizar menos reestruturacoes rigorosas do que a AVL durante atualizacoes.",
    )
    add_paragraph(
        doc,
        "Nas buscas, os tempos ficaram muito pequenos para as duas arvores, na faixa de milesimos de milissegundo. Por isso, pequenas diferencas podem ser influenciadas pelo ambiente de execucao, pelo temporizador e pela posicao do elemento 89 na arvore formada em cada repeticao.",
    )
    add_paragraph(
        doc,
        "Nas remocoes, a Vermelho-Preto tambem apresentou vantagem nas medicoes registradas, principalmente na remocao de elemento inexistente. A AVL manteve tempos baixos, mas sua rotina de remocao verifica e atualiza alturas no retorno da recursao, aumentando o custo constante.",
    )

    add_section_title(doc, "9. Interpretacao tecnica")
    add_paragraph(
        doc,
        "As duas arvores possuem complexidade assintotica O(log n) para busca, insercao e remocao. A AVL tende a manter balanceamento mais rigido, o que pode favorecer buscas. A Vermelho-Preto costuma realizar menos reestruturacoes, o que pode favorecer insercoes e remocoes.",
    )
    add_paragraph(
        doc,
        "Os resultados obtidos mostram que a notacao assintotica explica o crescimento esperado, mas a avaliacao empirica tambem evidencia a importancia dos custos constantes de cada implementacao.",
    )

    add_section_title(doc, "10. Conclusao")
    add_paragraph(
        doc,
        "A implementacao confirmou que AVL e Vermelho-Preto mantem desempenho eficiente para as operacoes avaliadas. Para os tamanhos executados neste ambiente, a Vermelho-Preto apresentou melhores medias em insercao e remocao, enquanto as buscas ficaram muito proximas.",
    )

    add_section_title(doc, "11. Observacoes finais para entrega")
    add_paragraph(
        doc,
        "O programa esta preparado para executar os casos completos do enunciado com python3 src/main.py --todos. Neste ambiente, foram executados apenas os testes rapidos, pois os casos n = 100.000, 1.000.000 e 10.000.000 com 50 repeticoes exigiriam tempo elevado e grande consumo de memoria.",
    )
    add_paragraph(
        doc,
        "Para a entrega em uma maquina Linux propria, recomenda-se executar a opcao completa e substituir os CSVs, graficos e esta secao pelos dados finais obtidos.",
    )


def main():
    doc = Document()
    configure_document(doc)
    summary = read_summary()
    ns, repetitions = read_execution_info()
    add_cover(doc, ns, repetitions)
    add_body(doc, summary, ns, repetitions)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()

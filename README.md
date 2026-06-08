# PAA-TP2 - Avaliacao empirica de arvores binarias

Aluno: Eric Anderson Ferreira Viana  
Disciplina: Projeto e Analise de Algoritmos  
Professor: Marcio Palheta Piedade, D.Sc.

Este projeto implementa manualmente duas arvores binarias balanceadas em Python:

- Arvore AVL
- Arvore Vermelho-Preto

O programa executa experimentos de insercao, busca e remocao, gera CSVs detalhados e resumidos e cria graficos comparativos.

## Execucao rapida

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 src/main.py --rapido
```

## Execucao completa

```bash
python3 src/main.py --todos
```

A execucao completa usa n = 1.000, 10.000, 100.000, 1.000.000 e 10.000.000, com 50 repeticoes.

## Execucao individual

```bash
python3 src/main.py --arvore avl --n 10000 --repeticoes 50
python3 src/main.py --arvore rb --n 10000 --repeticoes 50
```

## Saidas

- CSV detalhado: `resultados/resultados_detalhados.csv`
- CSV resumido: `resultados/resultados_resumidos.csv`
- Graficos: `graficos/busca.png`, `graficos/remocao.png`, `graficos/insercao.png`
- Relatorio: `relatorio.md`
- Manual: `manual.md`

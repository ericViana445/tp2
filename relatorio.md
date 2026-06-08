# Trabalho Pratico - TP2

## Avaliacao empirica de arvores binarias balanceadas

Instituicao: Universidade / Curso de Sistemas de Informacao  
Disciplina: Projeto e Analise de Algoritmos  
Professor: Marcio Palheta Piedade, D.Sc.  
Aluno: Eric Anderson Ferreira Viana  
Linguagem: Python 3  
Entrega: 07/06/2026  

Entradas previstas no enunciado: 1.000, 10.000, 100.000, 1.000.000 e 10.000.000 elementos.  
Repeticoes previstas no enunciado: 50 por valor de n.  
Execucao registrada neste relatorio: n = 1.000 e 10.000, com 3 repeticoes, usando a opcao `--rapido`.

## 1. Objetivo

O objetivo deste trabalho e implementar e comparar empiricamente duas arvores binarias balanceadas: a Arvore AVL e a Arvore Vermelho-Preto. A comparacao considera os tempos de insercao, busca e remocao para diferentes tamanhos de entrada.

## 2. Estrutura do projeto

```text
PAA-TP2-EricAndersonFerreiraViana/
|-- src/
|   |-- main.py
|   |-- avl_tree.py
|   |-- red_black_tree.py
|   |-- benchmark.py
|   |-- utils.py
|   `-- plot_results.py
|-- resultados/
|   |-- resultados_detalhados.csv
|   `-- resultados_resumidos.csv
|-- graficos/
|   |-- busca.png
|   |-- remocao.png
|   `-- insercao.png
|-- manual.md
|-- relatorio.md
|-- README.md
`-- requirements.txt
```

## 3. Como executar

Instalacao das dependencias para graficos:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Execucao rapida:

```bash
python3 src/main.py --rapido
```

Execucao completa:

```bash
python3 src/main.py --todos
```

Execucao individual:

```bash
python3 src/main.py --arvore avl --n 10000 --repeticoes 50
python3 src/main.py --arvore rb --n 10000 --repeticoes 50
```

## 4. Arvores avaliadas

### AVL

A Arvore AVL mantem o balanceamento por meio da altura dos nos. Apos insercoes e remocoes, o fator de balanceamento e verificado. Quando necessario, sao feitas rotacoes simples ou duplas para manter a diferenca de alturas dentro do limite permitido.

### Vermelho-Preto

A Arvore Vermelho-Preto usa cores nos nos para preservar propriedades de balanceamento. Apos insercoes e remocoes, o algoritmo corrige cores e realiza rotacoes para manter as regras da estrutura.

## 5. Metodologia experimental

Para cada valor de n, os inteiros de 1 ate n foram embaralhados com `random.shuffle()`. A geracao da lista aleatoria ocorreu antes da medicao de insercao. Quando as duas arvores foram executadas juntas, ambas receberam a mesma ordem aleatoria em cada repeticao.

As medicoes foram feitas com `time.perf_counter()` e registradas em milissegundos. Foram medidas as seguintes operacoes:

- Insercao de todos os n elementos.
- Busca do elemento existente 89.
- Busca do elemento inexistente n + 1.
- Remocao do elemento existente 89.
- Remocao do elemento inexistente n + 1.

Para a remocao, foi usada uma arvore preparada especificamente para esse teste, evitando interferencia nas medicoes de busca.

## 6. Resultados consolidados

Os resultados abaixo foram gerados a partir do arquivo `resultados/resultados_resumidos.csv`.

### Insercao

| Arvore | n | Media (ms) | Desvio padrao (ms) | Min (ms) | Max (ms) |
|---|---:|---:|---:|---:|---:|
| AVL | 1.000 | 11.805033 | 0.996251 | 10.992400 | 12.916500 |
| Vermelho-Preto | 1.000 | 2.658167 | 0.407827 | 2.193900 | 2.958600 |
| AVL | 10.000 | 156.596200 | 13.156129 | 141.450000 | 165.183300 |
| Vermelho-Preto | 10.000 | 31.987267 | 12.443230 | 23.483300 | 46.269000 |

### Busca

| Arvore | n | Tipo | Media (ms) | Desvio padrao (ms) | Min (ms) | Max (ms) |
|---|---:|---|---:|---:|---:|---:|
| AVL | 1.000 | Existente | 0.004800 | 0.002166 | 0.003500 | 0.007300 |
| AVL | 1.000 | Inexistente | 0.002133 | 0.000651 | 0.001500 | 0.002800 |
| Vermelho-Preto | 1.000 | Existente | 0.005533 | 0.005255 | 0.002400 | 0.011600 |
| Vermelho-Preto | 1.000 | Inexistente | 0.003133 | 0.002318 | 0.001600 | 0.005800 |
| AVL | 10.000 | Existente | 0.003533 | 0.000681 | 0.003000 | 0.004300 |
| AVL | 10.000 | Inexistente | 0.002133 | 0.000379 | 0.001700 | 0.002400 |
| Vermelho-Preto | 10.000 | Existente | 0.002933 | 0.000306 | 0.002600 | 0.003200 |
| Vermelho-Preto | 10.000 | Inexistente | 0.002533 | 0.001193 | 0.001700 | 0.003900 |

### Remocao

| Arvore | n | Tipo | Media (ms) | Desvio padrao (ms) | Min (ms) | Max (ms) |
|---|---:|---|---:|---:|---:|---:|
| AVL | 1.000 | Existente | 0.020233 | 0.004974 | 0.015000 | 0.024900 |
| AVL | 1.000 | Inexistente | 0.013367 | 0.003743 | 0.009100 | 0.016100 |
| Vermelho-Preto | 1.000 | Existente | 0.008033 | 0.000702 | 0.007300 | 0.008700 |
| Vermelho-Preto | 1.000 | Inexistente | 0.002467 | 0.000666 | 0.001900 | 0.003200 |
| AVL | 10.000 | Existente | 0.021633 | 0.003232 | 0.019200 | 0.025300 |
| AVL | 10.000 | Inexistente | 0.018967 | 0.001721 | 0.017000 | 0.020200 |
| Vermelho-Preto | 10.000 | Existente | 0.018267 | 0.013900 | 0.009600 | 0.034300 |
| Vermelho-Preto | 10.000 | Inexistente | 0.003367 | 0.001274 | 0.001900 | 0.004200 |

## 7. Graficos comparativos

Os graficos foram gerados a partir dos CSVs:

- `graficos/busca.png`
- `graficos/remocao.png`
- `graficos/insercao.png`

## 8. Analise dos resultados

Na execucao rapida, a Arvore Vermelho-Preto apresentou menor tempo medio de insercao para n = 1.000 e n = 10.000. Esse comportamento e coerente com a caracteristica da estrutura, que tende a realizar menos reestruturacoes rigorosas do que a AVL durante atualizacoes.

Nas buscas, os tempos foram muito pequenos para as duas arvores, na faixa de milesimos de milissegundo. Por isso, pequenas diferencas podem ser influenciadas pelo proprio ambiente de execucao, pelo temporizador e pela posicao do elemento 89 na arvore formada em cada repeticao.

Nas remocoes, a Vermelho-Preto tambem apresentou vantagem nas medicoes registradas, principalmente na remocao de elemento inexistente. A AVL manteve tempos baixos, mas sua rotina de remocao verifica e atualiza alturas no retorno da recursao, o que aumenta o custo constante da operacao.

## 9. Interpretacao tecnica

As duas arvores possuem complexidade assintotica O(log n) para busca, insercao e remocao. A AVL tende a manter uma arvore mais rigidamente balanceada, podendo favorecer buscas. A Vermelho-Preto costuma realizar menos reestruturacoes em insercoes e remocoes, o que pode favorecer atualizacoes dependendo da entrada e da implementacao.

## 10. Conclusao

A implementacao confirmou que AVL e Vermelho-Preto mantem desempenho eficiente para insercao, busca e remocao. Para os tamanhos executados neste ambiente, a Vermelho-Preto apresentou melhores medias em insercao e remocao, enquanto as buscas ficaram muito proximas.

Os resultados reforcam que a analise assintotica O(log n) explica o crescimento esperado das operacoes, mas a avaliacao empirica tambem evidencia a importancia dos custos constantes de cada implementacao.

## 11. Observacoes finais para entrega

O programa esta preparado para executar os casos completos do enunciado com `python3 src/main.py --todos`. Neste ambiente, foram executados apenas os testes rapidos, pois os casos n = 100.000, 1.000.000 e 10.000.000 com 50 repeticoes exigiriam tempo elevado e grande consumo de memoria. Em especial, n = 10.000.000 cria uma lista embaralhada muito grande e duas arvores com milhoes de nos por repeticao, tornando a execucao inadequada para este ambiente local de validacao.

Para a entrega final em uma maquina Linux propria, recomenda-se executar `python3 src/main.py --todos` e substituir os CSVs, graficos e esta secao de resultados pelos dados completos obtidos.

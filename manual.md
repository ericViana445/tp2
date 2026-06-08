# Manual de execucao

## 1. Requisitos

- Linux
- Python 3
- `pip`

As arvores foram implementadas apenas com bibliotecas padrao da linguagem. Para gerar graficos, o projeto usa `matplotlib`. O arquivo `requirements.txt` tambem inclui `pandas`, permitido pelo enunciado.

## 2. Instalacao

Na raiz do projeto, execute:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Teste rapido

Executa n = 1.000 e 10.000 com 3 repeticoes para as duas arvores.

```bash
python3 src/main.py --rapido
```

## 4. Teste completo do enunciado

Executa n = 1.000, 10.000, 100.000, 1.000.000 e 10.000.000 com 50 repeticoes.

```bash
python3 src/main.py --todos
```

Esse teste pode exigir muitas horas e grande quantidade de memoria, principalmente para n = 10.000.000.

## 5. Teste individual

```bash
python3 src/main.py --arvore avl --n 10000 --repeticoes 50
python3 src/main.py --arvore rb --n 10000 --repeticoes 50
```

Use `--acrescentar` para manter o CSV atual e adicionar novas medicoes:

```bash
python3 src/main.py --arvore avl --n 100000 --repeticoes 5 --acrescentar
```

## 6. Arquivos gerados

- `resultados/resultados_detalhados.csv`: uma linha por operacao medida.
- `resultados/resultados_resumidos.csv`: media, desvio padrao, menor tempo e maior tempo por grupo.
- `graficos/busca.png`: comparacao das buscas.
- `graficos/remocao.png`: comparacao das remocoes.
- `graficos/insercao.png`: comparacao das insercoes.

## 7. Observacoes importantes

- A lista aleatoria e gerada antes da medicao de insercao.
- Em cada repeticao, AVL e Vermelho-Preto recebem a mesma sequencia quando executadas juntas.
- A remocao usa uma arvore preparada especificamente para esse teste.
- O elemento existente usado nos testes e 89.
- O elemento inexistente usado nos testes e n + 1.

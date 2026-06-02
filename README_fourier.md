# Série de Fourier — Onda Quadrada

Aproxima uma onda quadrada de amplitude `h = 2` usando a série de Fourier com termos ímpares, gera um arquivo de dados compatível com XMGRACE e produz um gráfico comparativo com o erro absoluto (fenômeno de Gibbs).

---

## Fundamentação matemática

A série de Fourier de uma onda quadrada de amplitude `h` e período `2π` é dada por:

```
y(x) = h/2 + (2h/π) · Σ sin(i·x)/i,   i = 1, 3, 5, ...
```

O script utiliza todos os termos ímpares de `i = 1` até `i = t − 1 = 1999`, totalizando **1000 termos** na soma.

O intervalo avaliado é `[-5π, 3π]`, com `t = 2000` pontos igualmente espaçados.

---

## Requisitos

- Python 3.x  
- NumPy  
- Matplotlib  

Instalação das dependências:

```bash
pip install numpy matplotlib
```

---

## Como executar

```bash
python fourier.py
```

---

## Saídas

| Arquivo | Descrição |
|---|---|
| `Serie_de_Fourier.dat` | Pares `(x, y)` com 10 casas decimais, separados por tabulação — compatível com XMGRACE |
| `fourier.png` | Gráfico com dois painéis (série vs. onda exata e erro absoluto), fundo escuro, 150 dpi |

---

## Estrutura do gráfico

**Painel superior** — Série de Fourier vs. onda quadrada exata:
- Linha tracejada cinza: onda quadrada de referência.
- Linha azul: aproximação pela série de Fourier com 1000 termos.

**Painel inferior** — Erro absoluto `|y_fourier − y_exata|`:
- Destaca o **fenômeno de Gibbs**: oscilações que persistem nas descontinuidades da onda quadrada, independentemente do número de termos usados.

---

## Parâmetros configuráveis

| Variável | Valor padrão | Descrição |
|---|---|---|
| `h` | `2` | Amplitude da onda quadrada |
| `t` | `2000` | Número de pontos e limite superior dos índices ímpares |
| Intervalo | `[-5π, 3π]` | Domínio de avaliação da série |

Para aumentar a precisão da aproximação, aumente `t` (mais termos e mais pontos).

---

## Fenômeno de Gibbs

Mesmo com 1000 termos, a série de Fourier apresenta overshoot de aproximadamente **9%** da amplitude nas vizinhanças de cada descontinuidade. Esse comportamento é inerente à convergência de séries de Fourier em funções com saltos e não desaparece com o aumento do número de termos — apenas se concentra em uma região cada vez menor.

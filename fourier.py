"""
Série de Fourier de uma onda quadrada de amplitude h=2
no intervalo [-5π, 3π], com t=2000 pontos.

Recorrência: y(x) = h/2 + (2h/π) Σ sin(i·x)/i  (i ímpar)
"""

import numpy as np
import matplotlib.pyplot as plt

# ── Parâmetros ────────────────────────────────────────────────────────────────
h = 2
t = 2000
pi = np.pi

# ── Cálculo da série ──────────────────────────────────────────────────────────
# Vetor x: de -5π até -5π + 8π = 3π (mesmo intervalo do Fortran)
x = np.linspace(-5 * pi, -5 * pi + 8 * pi, t)      # shape (t,)

# Termos ímpares de i = 1, 3, 5, ..., t-1
i_impares = np.arange(1, t, 2)                      # shape (M,)

# Soma vetorizada: (t,) = soma sobre eixo 0 de (M, t)
soma = np.sum(np.sin(np.outer(i_impares, x)) / i_impares[:, None], axis=0)

y = (h / 2.0) + (2.0 * h / pi) * soma

# ── Arquivo .dat (compatível com XMGRACE) ─────────────────────────────────────
with open("Serie_de_Fourier.dat", "w") as f:
    for xi, yi in zip(x, y):
        f.write(f"{xi:.10f}\t{yi:.10f}\n")

print("Arquivo 'Serie_de_Fourier.dat' gerado.")

# ── Onda quadrada exata (referência) ─────────────────────────────────────────
def onda_quadrada(x, h):
    """Onda quadrada de amplitude h e período 2π."""
    return np.where(np.sin(x) >= 0, h, 0.0)

y_exata = onda_quadrada(x, h)

# ── Gráfico ───────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
fig.suptitle("Série de Fourier — Onda Quadrada", fontsize=13, fontweight="bold")

# Painel superior: série de Fourier vs onda exata
ax1 = axes[0]
ax1.plot(x / pi, y_exata, color="#bdc3c7", linewidth=1.0,
         linestyle="--", label="Onda quadrada exata", zorder=1)
ax1.plot(x / pi, y, color="#3a7bd5", linewidth=1.5,
         label=f"Série de Fourier ({len(i_impares)} termos)", zorder=2)
ax1.set_ylabel("y(x)", fontsize=11)
ax1.set_ylim(-0.5, 2.8)
ax1.axhline(0, color="white", linewidth=0.4, alpha=0.3)
ax1.legend(fontsize=9)
ax1.grid(True, alpha=0.25, linestyle=":")
ax1.set_facecolor("#0d0d1a")
fig.patch.set_facecolor("#0d0d1a")
for ax in axes:
    ax.tick_params(colors="gray")
    ax.xaxis.label.set_color("gray")
    ax.yaxis.label.set_color("gray")
    ax.title.set_color("white")
    for spine in ax.spines.values():
        spine.set_edgecolor("#222244")

# Painel inferior: erro |y_fourier - y_exata|
ax2 = axes[1]
erro = np.abs(y - y_exata)
ax2.fill_between(x / pi, erro, color="#e74c3c", alpha=0.6, label="|erro|")
ax2.set_xlabel("x / π", fontsize=11)
ax2.set_ylabel("|erro|", fontsize=11)
ax2.set_title("Erro absoluto (fenômeno de Gibbs nas descontinuidades)", fontsize=10)
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.25, linestyle=":")
ax2.set_facecolor("#0d0d1a")

# Marcações de π no eixo x
ticks = np.arange(-5, 4)
ax2.set_xticks(ticks)
ax2.set_xticklabels([f"{v}π" if v != 0 else "0" for v in ticks])
ax1.set_xticks(ticks)
ax1.set_xticklabels([f"{v}π" if v != 0 else "0" for v in ticks])

plt.tight_layout()
plt.savefig("fourier.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.show()

print("Gráfico salvo em 'fourier.png'.")
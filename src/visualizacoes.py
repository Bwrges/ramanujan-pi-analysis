import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import numpy as np

conn = sqlite3.connect("data/ramanujan_results.db")
df = pd.read_sql("SELECT * FROM ramanujan_results", conn)
conn.close()

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Análise da Fórmula de Ramanujan para π", fontsize=14)

# 1. Erro vs k
axes[0, 0].plot(df["k"], df["erro"], "o-", color="#2563eb")
axes[0, 0].set_title("Convergência — Erro vs k")
axes[0, 0].set_xlabel("k (termos)")
axes[0, 0].set_ylabel("Erro absoluto")

# 2. Log do erro
log_erro = np.log10(df["erro"].replace(0, np.nan))
axes[0, 1].plot(df["k"], log_erro, "s-", color="#7c3aed")
axes[0, 1].set_title("Erro Logarítmico (log₁₀)")
axes[0, 1].set_xlabel("k (termos)")
axes[0, 1].set_ylabel("log₁₀ (erro)")

# 3. Casas corretas
axes[1, 0].bar(df["k"], df["casas_corretas"], color="#059669")
axes[1, 0].set_title("Casas Corretas de π por Termo")
axes[1, 0].set_xlabel("k (termos)")
axes[1, 0].set_ylabel("Casas decimais")

# 4. Tempo de execução
axes[1, 1].plot(df["k"], df["tempo_ms"], "^-", color="#dc2626")
axes[1, 1].set_title("Custo Computacional")
axes[1, 1].set_xlabel("k (termos)")
axes[1, 1].set_ylabel("Tempo (ms)")

plt.tight_layout()
plt.savefig("data/graficos.png", dpi=150)
plt.show()
print("Gráficos salvos em data/graficos.png")
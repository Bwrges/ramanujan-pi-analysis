import pandas as pd
import sqlite3
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from calcular_pi import calcular_pi

def gerar_e_salvar(max_k=15):
    # 1. Gera os dados
    print(f"Calculando {max_k + 1} termos da série...")
    dados = calcular_pi(max_k)

    # 2. Cria o DataFrame
    df = pd.DataFrame(dados)
    print(df.to_string())

    # 3. Salva no SQLite
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect("data/ramanujan_results.db")
    df.to_sql("ramanujan_results", conn, if_exists="replace", index=False)
    print("\nDataset salvo em data/ramanujan_results.db")
    conn.close()
    return df

if __name__ == "__main__":
    gerar_e_salvar()
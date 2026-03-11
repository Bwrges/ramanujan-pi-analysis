import math
import time
from decimal import Decimal, getcontext

# Define precisão alta para os cálculos
getcontext().prec = 50

PI_REAL = 3.14159265358979323846264338327950288

def calcular_termo(k):
    """Calcula o k-ésimo termo da série de Ramanujan."""
    num = math.factorial(4 * k) * (1103 + 26390 * k)
    den = (math.factorial(k) ** 4) * (396 ** (4 * k))
    return num / den

def calcular_pi(max_k):
    """Retorna lista com dados de cada iteração."""
    resultados = []
    soma = 0
    for k in range(max_k + 1):
        inicio = time.perf_counter()
        soma += calcular_termo(k)
        pi_aprox = 9801 / (2 * math.sqrt(2) * soma)
        fim = time.perf_counter()
        erro = abs(PI_REAL - pi_aprox)
        casas = max(0, int(-math.log10(erro))) if erro > 0 else 50
        resultados.append({
            "k": k,
            "pi_aprox": pi_aprox,
            "erro": erro,
            "casas_corretas": casas,
            "tempo_ms": round((fim - inicio) * 1000, 5)
        })
    return resultados
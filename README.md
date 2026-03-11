# Ramanujan π — Data Analysis

Análise de convergência da fórmula de Ramanujan para calcular π.

## Tecnologias
- Python | Pandas | Matplotlib | NumPy | SQLite

## Insight Principal
A fórmula adiciona ~8 casas decimais corretas de π por termo.
Com apenas 3 termos já se obtém π correto em 50 casas decimais!




## 🚀 Como Rodar o Projeto

### Pré-requisitos
Antes de começar, você vai precisar ter instalado:
- [Python 3.9+](https://python.org/downloads)
- [Git](https://git-scm.com)
- [VS Code](https://code.visualstudio.com) (recomendado)

---

### 1️⃣ Clone o repositório
```bash
git clone https://github.com/Bwrges/ramanujan-pi-analysis.git
cd ramanujan-pi-analysis
```

### 2️⃣ Crie e ative o ambiente virtual
```bash
# Criar
python -m venv venv

# Ativar (Windows)
venv\Scripts\activate

# Ativar (Mac/Linux)
source venv/bin/activate
```

### 3️⃣ Instale as dependências
```bash
pip install -r requirements.txt
```

### 4️⃣ Gere o dataset
```bash
cd src
python gerar_dataset.py
```
> Gera a tabela com os resultados e salva em `data/ramanujan_results.db`

### 5️⃣ Gere os gráficos
```bash
python visualizacoes.py
```
> Os 4 gráficos aparecem na tela e são salvos em `data/graficos.png`

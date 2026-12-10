import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import warnings

warnings.filterwarnings('ignore')

CSV_FILE = 'alvaras_poa_2015_2025.csv'

# ── 1. Carga ─────────────────────────────────────────────────────────────────
df = pd.read_csv(CSV_FILE, encoding='utf-8-sig', low_memory=False)

print("=" * 60)
print("ANÁLISE EXPLORATÓRIA — ALVARÁS POA 2015-2025")
print("=" * 60)

# ── 2. Visão geral ────────────────────────────────────────────────────────────
print(f"\n[DIMENSÕES]  {df.shape[0]:,} registros  ×  {df.shape[1]} colunas")
print("\n[COLUNAS]")
print(df.dtypes.to_string())

print("\n[NULOS por coluna]")
nulls = df.isnull().sum()
nulls_pct = (nulls / len(df) * 100).round(1)
print(pd.concat([nulls, nulls_pct], axis=1, keys=['qtd', '%']).to_string())

print("\n[AMOSTRA — primeiras 3 linhas]")
print(df.head(3).to_string())

# ── 3. Preparação da coluna de data ──────────────────────────────────────────
DATE_COL = 'data_emissao_alvara'
if DATE_COL in df.columns:
    df[DATE_COL] = pd.to_datetime(df[DATE_COL], errors='coerce')
    df['ano'] = df[DATE_COL].dt.year
    df['mes'] = df[DATE_COL].dt.month
    print(f"\n[DATA] Range: {df[DATE_COL].min().date()} → {df[DATE_COL].max().date()}")
    print(f"       Datas inválidas: {df[DATE_COL].isna().sum():,}")

# ── 4. Estatísticas de colunas categóricas ───────────────────────────────────
CAT_COLS = ['bairro', 'atividade', 'mei']
for col in CAT_COLS:
    if col not in df.columns:
        continue
    print(f"\n[TOP 10 — {col.upper()}]")
    top = df[col].value_counts().head(10)
    top_pct = (top / len(df) * 100).round(1)
    print(pd.concat([top, top_pct], axis=1, keys=['qtd', '%']).to_string())

# ── 5. Coluna numérica 'area' ─────────────────────────────────────────────────
if 'area' in df.columns:
    df['area'] = pd.to_numeric(df['area'], errors='coerce')
    print("\n[ÁREA — estatísticas descritivas]")
    print(df['area'].describe().round(2).to_string())

# ── 6. Plots ──────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle('Alvarás POA 2015-2025 — Visão Geral', fontsize=14, fontweight='bold')

# 6a. Emissões por ano
if 'ano' in df.columns:
    ax = axes[0, 0]
    serie = df['ano'].value_counts().sort_index()
    ax.bar(serie.index, serie.values, color='steelblue', edgecolor='white')
    ax.set_title('Alvarás emitidos por ano')
    ax.set_xlabel('Ano')
    ax.set_ylabel('Quantidade')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
    ax.tick_params(axis='x', rotation=45)

# 6b. Top 10 bairros
if 'bairro' in df.columns:
    ax = axes[0, 1]
    top_b = df['bairro'].value_counts().head(10).sort_values()
    ax.barh(top_b.index, top_b.values, color='darkorange')
    ax.set_title('Top 10 bairros')
    ax.set_xlabel('Quantidade')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))

# 6c. Top 10 atividades
if 'atividade' in df.columns:
    ax = axes[1, 0]
    top_a = df['atividade'].value_counts().head(10).sort_values()
    labels = [str(l)[:40] for l in top_a.index]
    ax.barh(labels, top_a.values, color='seagreen')
    ax.set_title('Top 10 atividades')
    ax.set_xlabel('Quantidade')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))

# 6d. MEI vs Não-MEI
if 'mei' in df.columns:
    ax = axes[1, 1]
    mei_counts = df['mei'].value_counts()
    ax.pie(mei_counts.values, labels=mei_counts.index, autopct='%1.1f%%',
           colors=['#4C72B0', '#DD8452'], startangle=90)
    ax.set_title('MEI vs Não-MEI')

plt.tight_layout()
plt.savefig('eda_alvaras_overview.png', dpi=150, bbox_inches='tight')
print("\n[PLOT] Gráfico salvo em 'eda_alvaras_overview.png'")
plt.show()

print("\n[CONCLUÍDO]")

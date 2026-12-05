import json
import matplotlib.pyplot as plt

# Ficheiros gerados pelo Hyperfine
files = {
    'React Cold': 'results/react_cold.json',
    'React Warm': 'results/react_warm.json',
    'React tmpfs': 'results/react_tmpfs.json',
    'Redis Cold': 'results/redis_cold.json',
    'Redis Warm': 'results/redis_warm.json',
    'Redis tmpfs': 'results/redis_tmpfs.json'
}

data = {}

# Extração de métricas dos JSONs
for label, path in files.items():
    try:
        with open(path, 'r') as f:
            content = json.load(f)
            mean = content['results'][0]['mean']
            stddev = content['results'][0]['stddev']
            data[label] = {'mean': mean, 'stddev': stddev}
    except FileNotFoundError:
        data[label] = {'mean': 0, 'stddev': 0}

# Criação de 2 gráficos lado a lado (1 linha, 2 colunas)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

labels = ['Cold Cache\n(ext4)', 'Warm Cache\n(ext4)', 'tmpfs\n(RAM)']
colors = ['#1f77b4', '#ff7f0e', '#2ca02c'] # Azul, Laranja e Verde para manter o padrão

# --- GRÁFICO 1: REACT ---
react_means = [data['React Cold']['mean'], data['React Warm']['mean'], data['React tmpfs']['mean']]
react_std = [data['React Cold']['stddev'], data['React Warm']['stddev'], data['React tmpfs']['stddev']]

ax1.bar(labels, react_means, yerr=react_std, color=colors, capsize=5)
ax1.set_title('React (npm install) - I/O Bound')
ax1.set_ylabel('Tempo de Execução (s)')
ax1.grid(axis='y', linestyle='--', alpha=0.7)
# O eixo Y do React irá ajustar-se automaticamente entre 0 e ~4 segundos

# --- GRÁFICO 2: REDIS ---
redis_means = [data['Redis Cold']['mean'], data['Redis Warm']['mean'], data['Redis tmpfs']['mean']]
redis_std = [data['Redis Cold']['stddev'], data['Redis Warm']['stddev'], data['Redis tmpfs']['stddev']]

ax2.bar(labels, redis_means, yerr=redis_std, color=colors, capsize=5)
ax2.set_title('Redis (make) - CPU Bound')
ax2.set_ylabel('Tempo de Execução (s)')
ax2.grid(axis='y', linestyle='--', alpha=0.7)
# O eixo Y do Redis irá ajustar-se automaticamente entre 0 e ~260 segundos

# Ajustes finais da imagem
plt.suptitle('Impacto do Armazenamento no Desempenho (Escalas Independentes)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('results/grafico_separado.png')
print("\nGráfico atualizado e guardado em: results/grafico_separado.png")

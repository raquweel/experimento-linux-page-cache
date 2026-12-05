# Impacto do Page Cache na Performance de Build e de Instalações de Dependências de Projetos de Software

## Ambiente Experimental 

### Hardware

| Item | Utilizado |
|---|---|
| **Processador (vCPUs)** | Intel® Core™ i7-2620M × 4 |
| **Memória RAM** | 16 GB DDR3 1600 MT/s (2 x 8 GB) | 
| **Armazenamento** | SSD SATA de 480 GB | 

### Sistema Operacional e Kernel

| Item | Utilizado |
|---|---|
| **Distribuição** | Ubuntu Server (26.04.1 LTS) |
| **Kernel Linux** | 7.0.0-43-generic |
| **Controle de grupos** | cgroups v2 |
| **Acesso** | `sudo` |

### Runtimes, Compiladores e Ferramentas

| Item | Utilizado |
|---|---|
| **Node.js** | v22.22.1 LTS |
| **npm** | 9.2.0 |
| **Compilador C/C++ (GCC)** | 15.2.0 |
| **GNU Make** | v4.4.1 | 

---
  
### Projetos Avaliados (Workloads)

* **Node.js:** Projeto com dependências fixadas em commit específico do Git e arquivo `package-lock.json` congelado, garantindo que a árvore de dependências instalada seja idêntica em todas as **50 repetições**.
* **C/C++:** Projeto compilável via `make` com código-fonte e versão congelados (sem alterações), assegurando que o processo de compilação processe exatamente os mesmos arquivos em todas as **50 repetições**.

* ## Instalação de ferramentas necessárias
### Pacotes e pré-requisitos
```
sudo apt update
sudo apt install -y hyperfine git build-essential python3 python3-matplotlib nodejs npm linux-tools-common
```
## Para rodar o projeto

1. Abra um terminal e entre na pasta do projeto:
```bash
cd projeto/
```

2. Dê permissão de execução aos scripts (caso ainda não tenham) e execute o `setup_environment.sh` para preparar o ambiente:
```bash
chmod +x setup_environment.sh run_experiments.sh
./setup_environment.sh
```

3. Após o ambiente estar configurado, execute `run_experiments.sh` para rodar os testes (cold, warm e tmpfs) com React e Redis:
```bash
sudo ./run_experiments.sh
```

4. Aguarde a finalização e verifique os arquivos `.json` com os resultados gerados na pasta:
```bash
projeto/results/
```

5. Para gerar os gráficos (`grafico_preliminar.png` e `grafico_separado.png`) a partir das métricas coletadas, execute:
```bash
python3 generate_metrics_chart.py
```

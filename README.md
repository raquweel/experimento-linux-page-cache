# Impacto do Page Cache na Performance de Build e de Instalações de Dependências de Projetos de Software

## Hardware e Software

## Ambiente Experimental (Hardware e Software)

### Hardware

| Item | Utilizado |
|---|---|---|
| **Processador (vCPUs)** | Intel® Core™ i7-2620M × 4 |
| **Memória RAM** | 16 GB DDR3 1600 MT/s (2 x 8 GB) | 
| **Armazenamento** | SSD SATA de 480 GB | 

### Sistema Operacional e Kernel

| Item | Requisito | Utilizado |
|---|---|---|
| **Distribuição** | Ubuntu Server (26.04.1 LTS) |
| **Kernel Linux** | 7.0.0-43-generic |
| **Controle de grupos** | cgroups v2 |
| **Acesso** | `sudo` |

### Runtimes, Compiladores e Ferramentas

| Item | Utilizado |
|---|---|---|
| **Node.js** | v22.22.1 LTS |
| **npm** | 9.2.0 |
| **Compilador C/C++ (GCC)** | 15.2.0 |
| **GNU Make** | v4.4.1 | 

---

### Projetos Avaliados (Workloads)

* **Node.js:** Projeto com dependências fixadas em commit específico do Git e `package-lock.json` congelado, garantindo a mesma árvore de dependências em todas as **15 repetições**.
* **C/C++:** Projeto compilável via `make` com código-fonte e versão congelados (sem alterações), garantindo que o `make` processe exatamente os mesmos arquivos em todas as **15 repetições**.
  
### Projetos Avaliados (Workloads)

* **Node.js:** Projeto com dependências fixadas em commit específico do Git e arquivo `package-lock.json` congelado, garantindo que a árvore de dependências instalada seja idêntica em todas as **15 repetições**.
* **C/C++:** Projeto compilável via `make` com código-fonte e versão congelados (sem alterações), assegurando que o processo de compilação processe exatamente os mesmos arquivos em todas as **15 repetições**.

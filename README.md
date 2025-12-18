# 🏨 Hotel JMV - Sistema de Gestão Hoteleira

**Hotel JMV** é uma aplicação web modular desenvolvida em Python (Flask) para a gestão integral de uma unidade hoteleira. O sistema centraliza operações de Front-Office e Back-Office, desde a gestão de reservas e hóspedes até ao controlo financeiro e de recursos humanos.

Projeto desenvolvido no âmbito do **CTeSP de Tecnologias Informáticas** (UAlg).

---

## 🚀 Funcionalidades Principais

O sistema está dividido em módulos funcionais para facilitar a manutenção e escalabilidade:

### 🏠 Front-Office & Reservas
* **Gestão de Reservas:** Criação, visualização e cancelamento de estadias.
* **Gestão de Hóspedes:** Registo de clientes, histórico e perfis (incluindo fidelização).
* **Gestão de Quartos:** Controlo de disponibilidade, tipologias e estado da limpeza.

### 💼 Back-Office & Administração
* **Recursos Humanos (Staff):** Gestão de equipas, turnos e funções administrativas.
* **Financeiro:** Emissão de faturas, registo de consumos e relatórios básicos.
* **Fornecedores:** Base de dados de parceiros e fornecedores do hotel.

### 🛠️ Operações & Serviços
* **Serviços:** Gestão de serviços extra (ex: SPA, Restaurante).
* **Eventos:** Planeamento de eventos e conferências no hotel.
* **Marketing:** Gestão de campanhas e análise de dados.
* **Incidentes:** Registo e acompanhamento de avarias ou ocorrências.

---

## 💻 Stack Tecnológico

* **Backend:** Python 3 + Flask (Microframework).
* **Base de Dados:** MySQL / MariaDB (com conector customizado).
* **Frontend:** HTML5, CSS3, Jinja2 (Templates).
* **Containerização:** Docker & Docker Compose.
* **IDE Recomendado:** PyCharm / VS Code.

---

## ⚙️ Instalação e Execução

Existem duas formas de correr o projeto: via **Docker** (recomendado para consistência) ou **Manualmente**.

### Opção A: Via Docker (Recomendado)

Certifica-te que tens o Docker e Docker Compose instalados.

1.  **Clonar o repositório:**
    ```bash
    git clone [https://github.com/teu-user/hotel_jmv.git](https://github.com/teu-user/hotel_jmv.git)
    cd hotel_jmv
    ```

2.  **Construir e iniciar os contentores:**
    Este comando irá levantar a aplicação web e a base de dados automaticamente.
    ```bash
    docker-compose up --build
    ```

3.  **Aceder:**
    Abre o browser em: `http://localhost:5000`

### Opção B: Execução Manual (Local)

1.  **Criar ambiente virtual (Opcional, mas recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Linux/Mac
    # ou
    .\venv\Scripts\activate   # Windows
    ```

2.  **Instalar dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configurar Base de Dados:**
    * Certifica-te que tens um servidor MySQL a correr.
    * Importa o ficheiro `hotel_jmv_1.sql` ou `Exemplo Query Testar BD.sql` para a tua base de dados.
    * Verifica o ficheiro `config.py` ou `database.py` para ajustar as credenciais de acesso à BD.

4.  **Iniciar a aplicação:**
    ```bash
    python app.py
    ```

---

## 📂 Estrutura do Projeto

A arquitetura segue o padrão MVC (Model-View-Controller) adaptado ao Flask:

```text
hotel_jmv/
├── hotel_jmv_bd/          # Scripts SQL e backups da Base de Dados
├── hotel_jmv_interface/   # Aplicação Principal
│   ├── models/            # Lógica de dados (ex: guest_model.py, reservation_model.py)
│   ├── routes/            # Controladores/Rotas (ex: main_routes.py, admin_routes.py)
│   ├── templates/         # Interface Gráfica (HTML/Jinja2)
│   ├── static/            # Arquivos estáticos (CSS, JS, Imagens)
│   ├── app.py             # Ponto de entrada da aplicação
│   ├── config.py          # Configurações do servidor
│   └── database.py        # Gestor de conexões à BD
├── Dockerfile             # Configuração da imagem Docker da App
├── docker-compose.yaml    # Orquestração dos contentores (App + BD)
└── requirements.txt       # Lista de dependências Python

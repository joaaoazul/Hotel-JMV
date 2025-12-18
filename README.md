# 🏨 Hotel JMV - Hotel Management System

**Hotel JMV** is a modular web application developed in Python (Flask) for comprehensive hotel management. The system centralizes Front-Office and Back-Office operations, ranging from reservation and guest management to financial control and human resources.

Project developed within the scope of the **CTeSP in Information Technologies** (UAlg).

---

## 🚀 Key Features

The system is organized into functional modules to ensure maintainability and scalability:

### 🏠 Front-Office & Reservations
* **Reservation Management:** Create, view, and cancel stays.
* **Guest Management:** Client registration, history, and profiles (including loyalty programs).
* **Room Management:** Availability control, room types, and housekeeping status.

### 💼 Back-Office & Administration
* **Human Resources (Staff):** Team management, shifts, and administrative roles.
* **Financial:** Invoice issuance, consumption tracking, and basic reporting.
* **Suppliers:** Database of hotel partners and suppliers.

### 🛠️ Operations & Services
* **Services:** Management of extra services (e.g., SPA, Restaurant).
* **Events:** Planning of hotel events and conferences.
* **Marketing:** Campaign management and data analysis.
* **Incidents:** Logging and tracking of maintenance issues or occurrences.

---

## 💻 Tech Stack

* **Backend:** Python 3 + Flask (Microframework).
* **Database:** MySQL / MariaDB (with custom connector).
* **Frontend:** HTML5, CSS3, Jinja2 (Templates).
* **Containerization:** Docker & Docker Compose.
* **Recommended IDE:** PyCharm / VS Code.

---

## ⚙️ Installation & Setup

You can run the project in two ways: via **Docker** (recommended for consistency) or **Manually**.

### Option A: Via Docker (Recommended)

Ensure you have Docker and Docker Compose installed.

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/hotel_jmv.git](https://github.com/your-username/hotel_jmv.git)
    cd hotel_jmv
    ```

2.  **Build and start containers:**
    This command will set up both the web application and the database automatically.
    ```bash
    docker-compose up --build
    ```

3.  **Access:**
    Open your browser at: `http://localhost:5000`

### Option B: Manual Execution (Local)

1.  **Create a virtual environment (Optional but recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Linux/Mac
    # or
    .\venv\Scripts\activate   # Windows
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Database Configuration:**
    * Ensure a MySQL server is running.
    * Import the file `hotel_jmv_1.sql` or `Exemplo Query Testar BD.sql` into your database.
    * Check `config.py` or `database.py` to adjust database access credentials.

4.  **Run the application:**
    ```bash
    python app.py
    ```

---

## 📂 Project Structure

The architecture follows the MVC (Model-View-Controller) pattern adapted for Flask:

```text
hotel_jmv/
├── hotel_jmv_bd/          # SQL scripts and Database backups
├── hotel_jmv_interface/   # Main Application
│   ├── models/            # Data logic (e.g., guest_model.py, reservation_model.py)
│   ├── routes/            # Controllers/Routes (e.g., main_routes.py, admin_routes.py)
│   ├── templates/         # UI/Views (HTML/Jinja2)
│   ├── static/            # Static files (CSS, JS, Images)
│   ├── app.py             # Application entry point
│   ├── config.py          # Server configuration
│   └── database.py        # Database connection manager
├── Dockerfile             # App Docker image configuration
├── docker-compose.yaml    # Container orchestration (App + DB)
└── requirements.txt       # Python dependencies list

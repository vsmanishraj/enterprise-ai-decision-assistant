# Enterprise AI Decision Assistant

A production-grade, end-to-end AI system that ingests enterprise sales data, trains a regression model for sales forecasting, explains predictions using an LLM, and provides an interactive dashboard for decision support.

## 🏗 System Architecture

The system is composed of three main layers containerized with Docker:

1.  **Data & Model Engine**:
    - Synthetic data generation (`data/generate_data.py`)
    - automated training pipeline (`notebooks/train_model.py`)
    - Random Forest Regressor
2.  **Backend API (Flask)**:
    - Serves predictions via REST API
    - Generates business logic explanations (LLM integration)
3.  **Frontend Dashboard (Streamlit)**:
    - Interactive UI for scenario simulation
    - Visualizes KPIs and historical trends

## 🚀 Getting Started

### Prerequisites
- Docker & Docker Compose
- (Optional) OpenAI API Key for AI explanations

### Quick Start

1.  **Clone & Navigate**
    ```bash
    cd IBM
    ```

2.  **Generate Data & Train Model (Local)**
    Before building containers, ensure the artifacts exist:
    ```bash
    # Install dependencies
    pip install -r requirements.txt
    
    # Generate Dataset
    python3 data/generate_data.py
    
    # Train Model
    python3 notebooks/train_model.py
    ```

3.  **Run with Docker Compose**
    ```bash
    cd deployment
    docker-compose up --build
    ```

4.  **Access Services**
    - **Dashboard**: [http://localhost:8501](http://localhost:8501)
    - **API Health**: [http://localhost:5000/health](http://localhost:5000/health)

## 📂 Project Structure

```
IBM/
├── app/                 # Flask Backend API
├── dashboard/           # Streamlit Frontend
├── data/                # Datasets & Generators
├── deployment/          # Docker & Compose configs
├── model/               # Model Artifacts (.pkl)
├── notebooks/           # Training Scripts
├── requirements.txt     # Python Dependencies
└── README.md            # Documentation
```

## 🔧 Environment Variables

Create a `.env` file in the `deployment/` directory or pass variables to docker-compose:

- `OPENAI_API_KEY`: Required for the textual explanation feature.
- `API_URL`: URL of the backend API (default: http://sales-api:5000)

## 🧪 Verification

To manually verify the system:
1.  Check if `data/enterprise_sales.csv` exists.
2.  Check if `model/sales_model.pkl` exists.
3.  Ensure containers `sales-api` and `sales-dashboard` are running.

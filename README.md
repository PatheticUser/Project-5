# Database to DataFrame: PostgreSQL + Pandas Ingestion Pipeline
**Mastering Production Data Collection for NLP & ML Engineering**

---

## Project Overview
Every data science workflow begins with a single, critical step: **data collection**. In production environments, the most valuable data lives in relational databases—not in CSV files. This project demonstrates a complete professional pipeline from a **NeonDB (Serverless PostgreSQL)** instance to a **Pandas DataFrame** ready for high-performance analysis.

We explore three progressively modern approaches for data ingestion, mastering the transition from legacy drivers to cutting-edge, zero-copy protocols.

### Why This Project Matters
- **Production Reality:** 80% of real-world data lives in relational databases. SQL + Pandas integration is a core skill for Data & ML Engineers.
- **Architectural Evolution:** By implementing three driver approaches side-by-side, we see the evolution from row-by-row Python object conversion to high-speed columnar transfer.
- **Performance at Scale:** Understanding the "crossover point" where ADBC outperforms standard drivers is critical for handling large-scale production datasets.

---

## Technical Stack
| Component | Technology |
| :--- | :--- |
| **Database** | NeonDB (Serverless PostgreSQL) |
| **Data Library** | Pandas 2.x + PyArrow |
| **ORM / Engine** | SQLAlchemy 2.0 |
| **Legacy Driver** | `psycopg2-binary` |
| **Modern Driver** | `psycopg` (v3) |
| **Fastest Driver** | `adbc-driver-postgresql` (Apache Arrow native) |
| **Package Manager** | `uv` |
| **Environment** | Jupyter Notebook (`exploration.ipynb`) |

---

## The Three Eras of Ingestion

### 1. Legacy: `psycopg2` + SQLAlchemy 2.0
The most widely documented and battle-tested approach. It uses a C-based adapter and standard row-based retrieval.
- **Connection String:** `postgresql+psycopg2://user:pass@host:5432/db`
- **Best for:** Maintenance of legacy systems.

### 2. Modern: `psycopg` (v3) + SQLAlchemy 2.0
The current recommendation for new projects. A Python-native adapter supporting async operations, binary protocols, and pipeline mode.
- **Connection String:** `postgresql+psycopg://user:pass@host:5432/db`
- **Best for:** Most production applications today.

### 3. Fastest: ADBC (Apache Arrow Database Connectivity)
The cutting-edge approach. It bypasses SQLAlchemy entirely, using a zero-copy Arrow columnar transfer. This delivers **5–10x faster throughput** by avoiding row-by-row Python object conversion.
- **Best for:** Massive datasets and performance-critical pipelines.

---

## Project Phases

### Phase 1: PostgreSQL Setup & Database Design
1.  **NeonDB Configuration:** Provisioned a serverless PostgreSQL instance on Neon.tech.
2.  **Schema Design:** Created the `sales_data` table with proper constraints and primary keys using SQL DDL.
3.  **Data Population:** Utilized `data_generator.py` to perform high-performance batch insertion of 10,000+ realistic records.

### Phase 2: Implementation & Benchmarking
- Implemented all three ingestion approaches in `connection_tester.py` and `performance_analyzer.py`.
- Conducted comparative analysis to observe network latency impacts and driver efficiency.

### Phase 3: Advanced Pandas Functions
Mastered the full suite of Pandas database tools:
- `pd.read_sql()`: Universal reader.
- `pd.read_sql_table()` & `pd.read_sql_query()`: Specific retrieval patterns.
- `df.to_sql()`: Exporting results back to the database.
- **Memory Management**: Using `chunksize` in `memory_manager.py` for datasets exceeding RAM.
- **Type Safety**: Leveraging `dtype` and `parse_dates`.

---

## Performance Analysis
Running `performance_analyzer.py` reveals the efficiency of the ingestion stack.
- **Legacy (psycopg2):** Standard performance, influenced heavily by row-conversion overhead.
- **Modern (psycopg3):** Improved efficiency and better type handling.
- **Fastest (ADBC):** Significant throughput gains on larger datasets due to Arrow's columnar format.

---

## How to Run

1.  **Clone the Repository** and ensure `uv` is installed.
2.  **Setup Environment:**
    ```bash
    cp .env.example .env # Add your NeonDB/PostgreSQL URL
    ```
3.  **Install Dependencies:**
    ```bash
    uv sync
    ```
4.  **Execute the Pipeline:**
    ```bash
    uv run data_generator.py      # Seed the DB
    uv run performance_analyzer.py # Run benchmarks
    uv run memory_manager.py       # Test chunked reading
    ```
5.  **Interactive Exploration:**
    Open `exploration.ipynb` in your favorite IDE or JupyterLab for a guided walkthrough.

---

## Learning Outcomes
- [x] Configure and connect to cloud-native PostgreSQL (NeonDB).
- [x] Design relational schemas and populate data via batch SQL.
- [x] Compare three distinct Python-PostgreSQL driver architectures.
- [x] Master parameterized queries to prevent SQL injection.
- [x] Implement chunked reading for memory-intensive datasets.
- [x] Understand the paradigm shift brought by Apache Arrow and ADBC.

---
**The School of Artificial Intelligence (SAI)** | NLP Engineering | NAVTTC | Corvit Systems | Digital Pakistan
| NAVTTC | Corvit Systems | Digital Pakistan
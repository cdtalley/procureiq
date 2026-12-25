# Byte-sized overview for hiring managers

**ProcureIQ** is a working procurement analytics platform that shows how I design data infrastructure and ship analytics products—not just models.

**In one demo you’ll see:**
- Synthetic ERP extracts → PostgreSQL star schema with ETL data-quality gates
- Governed semantic spend cube (Direct/Indirect) shared by BI and an NL→SQL agent
- Price leakage (>5% variance), PVM, TCO, and maverick (off-contract) spend
- FastAPI data products with API-key auth + Streamlit executive UI
- Agent restricted to semantic views only, with auditable SQL returned

**Stack:** Python · PostgreSQL · SQLAlchemy · FastAPI · LangGraph · Streamlit/Plotly · Docker  

Optional DuckDB lakehouse path under `src/` adds should-cost, anomaly/risk scoring, and YAML semantic config for a portable warehouse demo (`python run_all.py`).

**Transferable to:** Microsoft Fabric, Power BI, Snowflake, Databricks, AWS.

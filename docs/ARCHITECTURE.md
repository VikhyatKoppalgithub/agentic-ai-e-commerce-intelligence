# System Architecture

## Architecture overview

```mermaid
flowchart TD
    A[Raw e-commerce clickstream] --> B[Python and DuckDB]
    B --> C[Processed Parquet datasets]
    C --> D[Amazon S3 data lake]
    D --> E[Amazon Redshift staging]
    E --> F[SQL analytical transformations]
    F --> G[Five analytical data marts]

    H[Business user] --> I[Streamlit interface]
    I --> J[Validated Agent Service]
    J --> K[Strands Agents]
    K <--> L[Local Qwen3 8B through Ollama]
    K --> M[Approved analytics tools]
    M --> N[Restricted Redshift Service]
    N --> G
    G --> N
    N --> M
    M --> K

    K --> O[Deterministic answer validation]
    O --> I
    I --> P[Altair charts and supporting evidence]
```

## Architecture layers

### 1. Data engineering layer

Python and DuckDB process the October-November 2019 historical
e-commerce clickstream dataset. Data preprocessing and Parquet
conversion prepare the dataset for cloud analytical processing.

### 2. Cloud storage layer

Amazon S3 stores processed analytical data.

### 3. Data warehouse layer

Amazon Redshift Serverless stores the staging dataset and
five analytical data marts.

SQL transformations support daily sales, pricing analysis,
RFM customer segmentation, cohort retention and executive KPIs.

### 4. Agentic AI layer

Strands Agents manages model-assisted analytics tool selection.

Qwen3 8B runs locally through Ollama. The agent selects approved
analytical tools instead of generating arbitrary database SQL.

### 5. Data access layer

The standalone Redshift service uses a restricted IAM role,
temporary credentials and an approved query catalog.

Database access is scoped to the analytical data marts.
Query budgets and request lifecycle controls constrain execution.

### 6. Reliability layer

The validated agent service applies deterministic numerical
answer generation to recognized business questions using
retrieved query evidence.

Common unsupported currency notation is withheld from
unverified model answers. Other model interpretations are
explicitly labeled as unverified.

### 7. Presentation layer

Streamlit provides an executive dashboard, conversational
analytics interface, query evidence and execution metadata.

Altair provides interactive graphical representations of
retrieved analytical records.

## Approved analytical tools

| Tool | Data mart | Historical rows |
|---|---|---:|
| get_daily_sales | daily_sales | 61 |
| get_price_performance | price_band_performance | 6 |
| get_rfm_segments | rfm_segments | 7 |
| get_customer_retention | customer_cohort_retention | 4 |
| get_business_kpis | business_kpis | 21 |

Total analytical mart rows: 99.

The preaggregated analytical tables allow the agent to retrieve
business evidence without scanning the full raw clickstream
for every conversational request.

## Request lifecycle

```mermaid
sequenceDiagram
    participant U as User
    participant S as Streamlit
    participant A as Validated Agent
    participant T as Approved Tools
    participant R as Amazon Redshift
    participant V as Answer Validator

    U->>S: Submit business question
    S->>A: Question and query budget
    A->>T: Select allowed analytics tool
    T->>R: Execute approved SQL
    R-->>T: Return aggregate records
    T-->>A: Return structured evidence
    A->>V: Validate supported numerical answer
    V-->>S: Answer and query evidence
    S-->>U: Display results and charts
```

## Design limitations

The deterministic validator covers supported question patterns.
It is not a universal semantic verifier.

The historical analysis does not provide current e-commerce
activity, forecasting or unrestricted customer-level access.

The application has been tested in the local development
environment and is not a publicly hosted enterprise service.

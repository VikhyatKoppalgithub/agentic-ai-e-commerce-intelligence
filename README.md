# Agentic AI E-Commerce Intelligence

An end-to-end cloud analytics and conversational business
intelligence application built on **109,950,743
historical e-commerce events**, combining cloud data engineering,
SQL analytics, local agentic AI and interactive visualization.

## Business problem

Large e-commerce clickstream datasets contain valuable
information about purchasing behavior, pricing performance,
customer segments and customer retention.

Business users often depend on technical analysts to retrieve
these metrics from a data warehouse.

This project demonstrates an alternative approach in which
users can ask natural-language questions, receive structured
database evidence and explore interactive visualizations
through a conversational analytics application.

## Project highlights

| Metric | Result |
|---|---:|
| Historical source events | 109,950,743 |
| Eligible unique users | 5,316,649 |
| Purchasing users | 697,470 |
| Analytical data marts | 5 |
| Approved agent analytics tools | 5 |
| Aggregated mart records | 99 |
| Application source files | 8 |
| Application source lines | 3,820 |
| Independent regression tests | 18/18 |

## Technology stack

| Layer | Technologies |
|---|---|
| Data preprocessing | Python, pandas, DuckDB, Parquet |
| Cloud data lake | Amazon S3 |
| Data warehouse | Amazon Redshift Serverless |
| Business analytics | SQL, analytical data marts |
| Agent orchestration | Strands Agents |
| Local LLM | Qwen3 8B |
| Inference runtime | Ollama |
| Application | Streamlit |
| Visualizations | Altair |
| Testing | Python unittest, Streamlit AppTest |
| Access controls | AWS IAM, STS, approved SQL catalog |

## System architecture

```mermaid
flowchart LR
    A[Raw CSV data] --> B[Python and DuckDB]
    B --> C[Amazon S3]
    C --> D[Amazon Redshift]
    D --> E[Analytical data marts]
    E <--> F[Strands Agents]
    F <--> G[Qwen3 and Ollama]
    F --> H[Answer validation]
    H --> I[Streamlit and Altair]
```

Detailed architecture and request flows are available in
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Analytical capabilities

- Executive business KPI reporting.
- Daily purchasing activity.
- Black Friday purchase-event analysis.
- Price-band performance.
- RFM customer segmentation.
- Customer cohort retention.
- Multi-tool business analysis.

## Selected business findings

| Business metric | Verified result |
|---|---:|
| Black Friday purchase events | 32,107 |
| October-November purchase value growth | 19.67% |
| Premium purchase value share | 25.05% |
| October-to-November retention | 26.30% |
| Returning October customers | 91,286 |

Purchase values are reported in the original dataset units.
Currency has not been independently established.

See [docs/BUSINESS_FINDINGS.md](docs/BUSINESS_FINDINGS.md)
for detailed analytical findings.

## Agent reliability and performance

The AI agent selects approved analytics tools rather than
generating arbitrary SQL statements.

During development, an exact-date query initially supplied
61 daily records to the language model.

Date-specific context projection reduced the returned
context to one relevant record.

In one observed before-and-after regression:

| Measurement | Original | Optimized |
|---|---:|---:|
| Records supplied to the model | 61 | 1 |
| Agent execution time | 40.93 seconds | 11.00 seconds |
| JSON context size | 15,206 bytes | 285 bytes |

This corresponds to an observed runtime reduction of 73.12%
and context reduction of 98.13% for that particular comparison.

These are individual development measurements, not a
generalized latency benchmark.

The reliability layer produces deterministic numerical
answers directly from retrieved evidence for recognized
business questions. Other model interpretations are labeled
as unverified.

## Security and resource controls

- Restricted analytics IAM role.
- Temporary STS credentials.
- Approved read-only analytics queries.
- Arbitrary SQL disabled.
- Request-level query budgets.
- Database access disabled between requests.
- Restricted analytical data mart access.
- Redshift compute-capacity and usage-limit controls.
- Local LLM inference.

These controls reduce risk and resource usage but do not
constitute a comprehensive security audit or guaranteed
AWS account spending cap.

## Validation

- Six supported business scenarios tested offline.
- Four historical live integration scenarios reconciled
  after visualization recovery.
- Eight unauthorized query inputs rejected during offline
  regression.
- Three application-level regression scenarios passed,
  including one new live Redshift numerical regression.
- All 18 independent numerical regression tests passed.

The live executive KPI regression corrected an earlier
LLM numerical reporting defect and reproduced the verified
premium purchase value of 126,526,966.54.

## Project structure

```text
app/
    streamlit_app.py

src/
    __init__.py
    agent_service.py
    analytics_tools.py
    answer_validation.py
    redshift_service.py
    validated_agent_service.py
    visualization_service.py

tests/
    test_module09_reliability.py
    fixtures/
        analytics_regression_fixture.json

docs/
    ARCHITECTURE.md
    BUSINESS_FINDINGS.md
    CONFIGURATION.md
    PUBLICATION_CHECKLIST.md

requirements-runtime.txt
requirements.txt
REPRODUCIBILITY.md
README.md
```

## Running the offline tests

```bash
python -m unittest discover -s tests -p test_module09_reliability.py -v
```

## Running the live application

After provisioning the required AWS resources and preparing
the private runtime configuration:

```bash
python -m streamlit run app/streamlit_app.py
```

See [docs/CONFIGURATION.md](docs/CONFIGURATION.md)
and [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for prerequisites.

## Dataset and publication

The historical dataset covers October-November 2019.

Raw datasets, account-specific configuration, private reports
and unreviewed notebook outputs are excluded from publication.

The original dataset source, attribution requirements and
redistribution rights must be reviewed before public release.

## Limitations

The project is a locally tested analytics application and
professional portfolio demonstration rather than a deployed
enterprise production service.

The deterministic answer validator covers recognized question
patterns. Arbitrary model interpretations should not be treated
as independently verified numerical answers.

The historical dataset does not support real-time operational
monitoring or unrestricted forecasting.

## Dataset and Acknowledgments

This project uses the eCommerce behavior data from
multi category store dataset for October and November 2019.

- Source: [Kaggle Dataset](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store)
- Data Provider: [REES46 Marketing Platform](https://rees46.com/en/datasets)
- Total Source Records: 109,950,743

Raw and processed datasets are not included in this repository.
# Application Configuration

## Verified development environment

- Python 3.14.6
- Local Ollama inference
- Qwen3 8B model
- Strands Agents
- Streamlit
- Altair
- Amazon Redshift Serverless
- Amazon S3

## 1. Python environment

Create and activate a virtual environment from the project root.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-runtime.txt
```

The pinned runtime requirements describe direct dependencies
from the verified local environment. A completely fresh
installation has not been independently validated.

The existing requirements.txt additionally supports the
historical development notebooks.

## 2. Offline testing

No AWS infrastructure is required to run the standalone
numerical regression suite.

```bash
python -m unittest discover -s tests -p test_module09_reliability.py -v
```

The tests use sanitized aggregate fixtures and mocked agent execution.

## 3. Local inference

Install Ollama and make the Qwen3 8B model available.

```bash
ollama pull qwen3:8b
ollama serve
```

The application expects a loopback Ollama endpoint.
The model does not require a hosted inference API key.

## 4. Live AWS infrastructure

Live application operation requires the following pre-existing
infrastructure and authorization:

- An AWS CLI profile associated with the development account.
- A Redshift Serverless workgroup and database.
- A restricted IAM role for agent analytics.
- Temporary credential-based authentication.
- Five approved analytical data marts.
- An approved SQL query catalog with integrity hashes.
- Appropriate Redshift compute usage controls.

Do not use AWS root credentials or administrator credentials
as the agent's database identity.

## 5. Private runtime configuration

The verified local application currently uses:

- config/module07_agent_runtime_config.json
- reports/module08/module08_dashboard_snapshot.json

These are private, environment-specific artifacts generated
during the original development modules.

The runtime configuration contains the AWS profile,
workgroup, database, restricted role, local LLM configuration,
agent controls and approved query catalog.

The dashboard snapshot contains verified aggregate data
used during initial dashboard rendering.

Public repository users must create their own corresponding
configuration and infrastructure artifacts. The private files
must not be copied into a public repository.

## 6. Launch application

After the required local configuration is available:

```bash
python -m streamlit run app/streamlit_app.py
```

The live application requires functioning AWS connectivity.
The offline numerical tests do not require live cloud resources.

## 7. Cost responsibility

The verified development environment uses constrained
Redshift compute capacity and usage limits.

These controls do not guarantee a total AWS account spending cap.
Storage and other AWS service charges can continue.

Review actual billing in the AWS Billing console.

## 8. Historical notebooks

The historical development notebooks may submit cloud queries,
recreate resources or overwrite generated source files.

Do not rerun the entire notebook sequence simply to execute
the finished application.

See REPRODUCIBILITY.md for the independent test workflow.

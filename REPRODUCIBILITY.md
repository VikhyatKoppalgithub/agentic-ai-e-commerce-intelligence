# Project Reproducibility

## Verified development environment

- Python: 3.14.6
- Operating system: Darwin
- Architecture: arm64
- Application: Streamlit
- Agent framework: Strands Agents
- Local model: qwen3:8b through Ollama
- Cloud warehouse: Amazon Redshift Serverless

## Dependency files

- requirements.txt: existing notebook environment requirements.
- requirements-runtime.txt: pinned direct application dependencies.

The runtime dependency list is not a complete transitive lock.
A fresh installation on another machine has not yet been tested.

## Run offline regression tests

From the project root, activate the project's virtual environment.

```bash
python -m unittest discover -s tests -p test_module09_reliability.py -v
```

The tests use sanitized historical aggregate fixtures and mocked
agent execution. AWS credentials and a running Ollama service
are not required for these numerical tests.

## Run the application

Start Ollama with the required qwen3:8b model available.

The existing application requires a locally configured AWS profile,
restricted analytics IAM role, approved SQL catalog and project
runtime configuration.

From the project root:

```bash
python -m streamlit run app/streamlit_app.py
```

## Historical development notebooks

Notebooks for Modules 1 through 9 record the original development
and validation process.

Do not use Run All indiscriminately on the historical notebooks.
Earlier recovery cells depend on the original failure conditions,
and some earlier development cells regenerate application source
or perform live cloud operations.

The independent offline regression suite is the preferred way
to reproduce numerical reliability tests without rebuilding AWS
resources or invoking the local model.

Historical notebook recovery logic has been preserved rather
than rewritten. The standalone test path mitigates this
reproducibility limitation.

## Private artifacts

Do not publish raw data, real environment credentials, account-specific
runtime configuration, private validation reports or unreviewed
notebook outputs.

The original notebooks and datasets remain on the development
machine. Review licensing and privacy before publishing even
sanitized aggregate fixtures.

Review Git's tracked files and existing commit history before
pushing the project to a public repository.

## Regression scope

The standalone suite verifies deterministic answer generation,
the original numerical defect, evidence integrity, currency
notation safeguards, and mocked agent integration.

Earlier Module 9 reports separately document live Redshift
and Streamlit regression results.

These tests are not a comprehensive security audit and do not
establish universal natural-language answer accuracy.

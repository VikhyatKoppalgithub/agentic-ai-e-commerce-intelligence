
"""Restricted Redshift service for e-commerce analytics."""

import json
import time
import hashlib

from pathlib import Path
from threading import RLock

import boto3

from botocore.config import Config


# Query hashes are pinned to the validated Module 7 catalog.

PINNED_HASHES = {'get_daily_sales': 'b1ab3a18dea512ad7db47b77dac43cb3420f066fb5abb08cc6285e0faf7619a3', 'get_price_performance': '2bf30d7ec474270336980cca842f290dcf3fcb07058fe1a898afacff3c662561', 'get_rfm_segments': 'b7bf78e183adbf11c67e9c41d92262982e8464127c6ff43b0d491a6ab3ec70b3', 'get_customer_retention': 'afe06aadaf7a53acf8928189206fc25ea3194e376b2f980bc3be2c8118c502b0', 'get_business_kpis': '91697bb6e92bb0dadac4847083bfe10ca9cca3590463b7c9f61ab932ecb60c98'}

APPROVED_TABLES = {
    "get_daily_sales":
        "ecommerce_analytics.daily_sales",

    "get_price_performance":
        "ecommerce_analytics.price_band_performance",

    "get_rfm_segments":
        "ecommerce_analytics.rfm_segments",

    "get_customer_retention":
        "ecommerce_analytics.customer_cohort_retention",

    "get_business_kpis":
        "ecommerce_analytics.business_kpis"
}

EXPECTED_ROWS = {
    "get_daily_sales": 61,
    "get_price_performance": 6,
    "get_rfm_segments": 7,
    "get_customer_retention": 4,
    "get_business_kpis": 21
}


class RedshiftService:

    def __init__(self, config_path=None):

        self.root = Path(__file__).resolve().parents[1]

        self.config_path = Path(
            config_path
            or self.root / "config"
            / "module07_agent_runtime_config.json"
        )

        self.runtime = json.loads(
            self.config_path.read_text(
                encoding="utf-8"
            )
        )

        self.aws = self.runtime["aws"]

        self.queries = self.runtime[
            "approved_queries"
        ]

        self.lock = RLock()

        self.api_calls = 0
        self.sql_statements = 0
        self.analytics_queries = 0

        self.connected = False

        self.role_session = None
        self.data_client = None

        self.session_started = 0.0
        self.controls_checked = 0.0

        self.last_compute_controls = {}

        self.client_config = Config(
            connect_timeout=10,
            read_timeout=30,
            retries={
                "mode": "standard",
                "total_max_attempts": 3
            }
        )

        self._validate_catalog()

        self.base_session = boto3.Session(
            profile_name=self.aws["profile"],
            region_name=self.aws["region"]
        )

        # Original profile is used for control-plane
        # verification and STS role assumption only.

        self.sts = self.base_session.client(
            "sts",
            config=self.client_config
        )

        self.redshift_serverless = (
            self.base_session.client(
                "redshift-serverless",
                config=self.client_config
            )
        )

    # ==================================================================
    # APPROVED QUERY VALIDATION
    # ==================================================================

    def _validate_catalog(self):

        if set(self.queries) != set(APPROVED_TABLES):

            raise RuntimeError(
                "Unexpected approved query inventory."
            )

        for query_id in APPROVED_TABLES:

            self.resolve(query_id)

    def resolve(self, query_id):

        if type(query_id) is not str:

            raise TypeError(
                "Query ID must be a string."
            )

        if query_id not in APPROVED_TABLES:

            raise PermissionError(
                "Query ID is not approved."
            )

        query = self.queries[query_id]

        if query["table"] != APPROVED_TABLES[query_id]:

            raise PermissionError(
                "Unexpected query source table."
            )

        if query["expected_rows"] != EXPECTED_ROWS[query_id]:

            raise RuntimeError(
                "Unexpected approved row count."
            )

        if query["model_supplied_parameters"] is not False:

            raise PermissionError(
                "Model-supplied SQL parameters are prohibited."
            )

        sql = query["sql"]

        computed_hash = hashlib.sha256(
            sql.encode("utf-8")
        ).hexdigest()

        if (
            computed_hash != query["sha256"]
            or computed_hash != PINNED_HASHES[query_id]
        ):

            raise PermissionError(
                "Approved SQL integrity validation failed."
            )

        if not sql.lstrip().upper().startswith("SELECT"):

            raise PermissionError(
                "Only approved SELECT queries are supported."
            )

        max_rows = query["max_rows"]

        if (
            type(max_rows) is not int
            or max_rows < EXPECTED_ROWS[query_id]
            or max_rows > 1000
        ):

            raise RuntimeError(
                "Invalid approved result-size limit."
            )

        return dict(query)

    # ==================================================================
    # AWS API CALL ACCOUNTING
    # ==================================================================

    def _api(self, method, **kwargs):

        self.api_calls += 1

        return method(**kwargs)

    # ==================================================================
    # LIVE COMPUTE COST CONTROLS
    # ==================================================================

    def verify_compute_controls(self, force=False):

        with self.lock:

            if (
                not force
                and self.controls_checked > 0
                and time.monotonic()
                - self.controls_checked < 60
            ):

                return dict(
                    self.last_compute_controls
                )

            workgroup = self._api(
                self.redshift_serverless.get_workgroup,
                workgroupName=self.aws["workgroup"]
            )["workgroup"]

            if workgroup.get("status") != "AVAILABLE":

                raise RuntimeError(
                    "Redshift workgroup is not available."
                )

            if workgroup.get("baseCapacity") != 4:

                raise RuntimeError(
                    "Unexpected Redshift base capacity."
                )

            if workgroup.get("maxCapacity") != 8:

                raise RuntimeError(
                    "Unexpected Redshift maximum capacity."
                )

            if workgroup.get("publiclyAccessible") is not False:

                raise PermissionError(
                    "Redshift public accessibility is enabled "
                    "or could not be verified."
                )

            workgroup_arn = workgroup["workgroupArn"]

            limits = []
            token = None

            while True:

                arguments = {
                    "resourceArn": workgroup_arn
                }

                if token:
                    arguments["nextToken"] = token

                page = self._api(
                    self.redshift_serverless.list_usage_limits,
                    **arguments
                )

                limits.extend(
                    page.get("usageLimits", [])
                )

                token = page.get("nextToken")

                if not token:
                    break

            # Use resourceArn alone in the API call.
            # Filter usageType locally.

            compute_limits = [
                limit
                for limit in limits
                if (
                    limit.get("resourceArn") == workgroup_arn
                    and limit.get("usageType")
                    == "serverless-compute"
                )
            ]

            if len(compute_limits) != 2:

                raise RuntimeError(
                    "Unexpected compute usage limit inventory."
                )

            daily = [
                limit
                for limit in compute_limits
                if (
                    str(limit.get("period")).lower()
                    == "daily"
                    and limit.get("amount") == 20
                    and limit.get("breachAction")
                    == "emit-metric"
                )
            ]

            monthly = [
                limit
                for limit in compute_limits
                if (
                    str(limit.get("period")).lower()
                    == "monthly"
                    and limit.get("amount") == 60
                    and limit.get("breachAction")
                    == "deactivate"
                )
            ]

            if len(daily) != 1 or len(monthly) != 1:

                raise RuntimeError(
                    "Required compute cost controls "
                    "could not be verified."
                )

            self.last_compute_controls = {
                "status": "VERIFIED",
                "base_capacity_rpu": 4,
                "maximum_capacity_rpu": 8,
                "public_access": False,
                "daily_metric_threshold": 20,
                "monthly_compute_limit": 60,
                "monthly_breach_action": "deactivate"
            }

            self.controls_checked = time.monotonic()

            return dict(
                self.last_compute_controls
            )

    # ==================================================================
    # TEMPORARY RESTRICTED SESSION
    # ==================================================================

    def connect(self):

        with self.lock:

            self.verify_compute_controls()

            if (
                self.connected
                and self.data_client is not None
                and time.monotonic()
                - self.session_started < 2700
            ):

                return {
                    "status": "CONNECTED",
                    "database_user": self.aws[
                        "database_user"
                    ]
                }

            self.connected = False
            self.data_client = None

            response = self._api(
                self.sts.assume_role,
                RoleArn=self.aws["role_arn"],
                RoleSessionName="ecommerce-streamlit-agent",
                DurationSeconds=3600
            )

            credentials = response["Credentials"]

            self.role_session = boto3.Session(
                aws_access_key_id=credentials[
                    "AccessKeyId"
                ],
                aws_secret_access_key=credentials[
                    "SecretAccessKey"
                ],
                aws_session_token=credentials[
                    "SessionToken"
                ],
                region_name=self.aws["region"]
            )

            role_sts = self.role_session.client(
                "sts",
                config=self.client_config
            )

            identity = self._api(
                role_sts.get_caller_identity
            )

            account_id = self.aws[
                "role_arn"
            ].split(":")[4]

            role_name = self.aws[
                "role_arn"
            ].split("/")[-1]

            expected_arn = (
                f"arn:aws:sts::{account_id}:"
                f"assumed-role/{role_name}/"
                "ecommerce-streamlit-agent"
            )

            if identity["Arn"] != expected_arn:

                raise PermissionError(
                    "Restricted IAM identity verification failed."
                )

            self.data_client = (
                self.role_session.client(
                    "redshift-data",
                    config=self.client_config
                )
            )

            try:

                self._verify_database_permissions()

            except Exception:

                self.data_client = None

                raise

            self.session_started = time.monotonic()
            self.connected = True

            return {
                "status": "CONNECTED",
                "database_user": self.aws[
                    "database_user"
                ],
                "authentication": (
                    "temporary_sts_credentials"
                )
            }

    # ==================================================================
    # REDSHIFT FIELD DECODING
    # ==================================================================

    @staticmethod
    def decode_field(field):

        if field.get("isNull") is True:

            return None

        for key in [
            "stringValue",
            "longValue",
            "doubleValue",
            "booleanValue"
        ]:

            if key in field:

                return field[key]

        raise RuntimeError(
            "Unsupported Redshift result field type."
        )

    @staticmethod
    def as_bool(value):

        if isinstance(value, bool):

            return value

        if isinstance(value, str):

            normalized = value.strip().lower()

            if normalized in {
                "true", "t", "1"
            }:

                return True

            if normalized in {
                "false", "f", "0"
            }:

                return False

        if type(value) is int and value in {0, 1}:

            return bool(value)

        raise RuntimeError(
            "Unexpected database permission value."
        )

    # ==================================================================
    # PRIVATE DATA API EXECUTION
    # ==================================================================

    def _execute(self, sql, label, max_rows):

        client = self.data_client

        if client is None:

            raise RuntimeError(
                "Restricted Data API connection unavailable."
            )

        response = self._api(
            client.execute_statement,
            WorkgroupName=self.aws["workgroup"],
            Database=self.aws["database"],
            Sql=sql,
            StatementName=label
        )

        statement_id = response["Id"]

        self.sql_statements += 1

        started = time.monotonic()

        while True:

            metadata = self._api(
                client.describe_statement,
                Id=statement_id
            )

            status = metadata["Status"]

            if status == "FINISHED":
                break

            if status in {"FAILED", "ABORTED"}:

                raise RuntimeError(
                    f"Redshift statement {status}: "
                    f"{metadata.get('Error', 'Unknown error')}"
                )

            if time.monotonic() - started > 120:

                self._api(
                    client.cancel_statement,
                    Id=statement_id
                )

                raise TimeoutError(
                    "Redshift statement exceeded 120 seconds."
                )

            time.sleep(2)

        if not metadata.get("HasResultSet", False):

            raise RuntimeError(
                "Expected a query result set."
            )

        rows = []
        token = None

        while True:

            arguments = {
                "Id": statement_id
            }

            if token:
                arguments["NextToken"] = token

            result = self._api(
                client.get_statement_result,
                **arguments
            )

            columns = [
                column["name"]
                for column in result["ColumnMetadata"]
            ]

            for record in result["Records"]:

                if len(record) != len(columns):

                    raise RuntimeError(
                        "Unexpected Redshift row structure."
                    )

                if len(rows) >= max_rows:

                    raise RuntimeError(
                        "Approved query result-size limit exceeded."
                    )

                rows.append({
                    column: self.decode_field(field)
                    for column, field in zip(
                        columns,
                        record
                    )
                })

            token = result.get("NextToken")

            if not token:
                break

        return {
            "rows": rows,
            "statement_id": statement_id,
            "elapsed_seconds": round(
                time.monotonic() - started,
                2
            )
        }

    # ==================================================================
    # DATABASE-LEVEL PERMISSION DIAGNOSTIC
    # ==================================================================

    def _verify_database_permissions(self):

        expressions = [
            "current_user AS database_user",

            "current_database() AS database_name",

            (
                "has_schema_privilege("
                "'ecommerce_analytics', "
                "'USAGE') AS analytics_usage"
            ),

            (
                "has_schema_privilege("
                "'ecommerce_analytics', "
                "'CREATE') AS analytics_create"
            ),

            (
                "has_schema_privilege("
                "'ecommerce_staging', "
                "'USAGE') AS staging_usage"
            )
        ]

        privileges = [
            "SELECT",
            "INSERT",
            "UPDATE",
            "DELETE",
            "DROP",
            "REFERENCES"
        ]

        for index, table in enumerate(
            APPROVED_TABLES.values()
        ):

            for privilege in privileges:

                expressions.append(
                    f"has_table_privilege("
                    f"'{table}', "
                    f"'{privilege}') "
                    f"AS t{index}_{privilege.lower()}"
                )

        diagnostic_sql = (
            "SELECT "
            + ", ".join(expressions)
        )

        result = self._execute(
            diagnostic_sql,
            "module08_permission_diagnostic",
            max_rows=1
        )

        if len(result["rows"]) != 1:

            raise RuntimeError(
                "Database identity diagnostic failed."
            )

        row = result["rows"][0]

        if row["database_user"] != self.aws["database_user"]:

            raise PermissionError(
                "Unexpected Redshift database user."
            )

        if row["database_name"] != self.aws["database"]:

            raise PermissionError(
                "Unexpected Redshift database."
            )

        if not self.as_bool(row["analytics_usage"]):

            raise PermissionError(
                "Analytics schema access is unavailable."
            )

        if self.as_bool(row["analytics_create"]):

            raise PermissionError(
                "Unexpected analytics schema CREATE privilege."
            )

        if self.as_bool(row["staging_usage"]):

            raise PermissionError(
                "Unexpected staging schema access."
            )

        for index in range(len(APPROVED_TABLES)):

            if not self.as_bool(
                row[f"t{index}_select"]
            ):

                raise PermissionError(
                    "Required SELECT permission unavailable."
                )

            for privilege in privileges[1:]:

                if self.as_bool(
                    row[
                        f"t{index}_{privilege.lower()}"
                    ]
                ):

                    raise PermissionError(
                        "Unexpected database write privilege."
                    )

    # ==================================================================
    # PUBLIC APPROVED QUERY INTERFACE
    # ==================================================================

    def execute(self, query_id):

        with self.lock:

            # Validation occurs before any AWS calls.

            query = self.resolve(query_id)

            self.connect()

            result = self._execute(
                query["sql"],
                f"module08_{query_id}",
                max_rows=query["max_rows"]
            )

            self.analytics_queries += 1

            rows = result["rows"]

            if len(rows) != EXPECTED_ROWS[query_id]:

                raise RuntimeError(
                    "Approved data mart row count mismatch."
                )

            return {
                "status": "OK",
                "query_id": query_id,
                "source_table": query["table"],
                "row_count": len(rows),
                "rows": rows,
                "statement_id": result[
                    "statement_id"
                ],
                "elapsed_seconds": result[
                    "elapsed_seconds"
                ]
            }

    # ==================================================================
    # CONNECTION HEALTH AND METRICS
    # ==================================================================

    def metrics(self):

        with self.lock:

            return {
                "connected": self.connected,
                "aws_api_calls": self.api_calls,
                "sql_statements": self.sql_statements,
                "analytics_queries": self.analytics_queries
            }

    def disconnect(self):

        with self.lock:

            self.connected = False
            self.role_session = None
            self.data_client = None
            self.session_started = 0.0

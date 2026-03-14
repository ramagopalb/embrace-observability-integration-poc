"""
Flask API with OpenTelemetry instrumentation.
Demonstrates automatic and manual instrumentation for Embrace Solutions Engineer POC.
"""
from flask import Flask, jsonify, request
from opentelemetry import trace
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry import metrics
import logging
import os
import time

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# OpenTelemetry setup
resource = Resource.create({"service.name": "embrace-poc-flask-api"})

# Trace provider
trace.set_tracer_provider(TracerProvider(resource=resource))
tracer = trace.get_tracer(__name__)

# OTLP exporter for traces
otlp_trace_exporter = OTLPSpanExporter(
    endpoint=os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4317"),
    insecure=True
)
trace.get_tracer_provider().add_span_processor(BatchSpanProcessor(otlp_trace_exporter))

# Metric provider
metric_reader = PeriodicExportingMetricReader(
    OTLPMetricExporter(
        endpoint=os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4317"),
        insecure=True
    )
)
metrics.set_meter_provider(MeterProvider(resource=resource, metric_readers=[metric_reader]))
meter = metrics.get_meter(__name__)

# Custom metrics
request_counter = meter.create_counter(
    "api_requests_total",
    description="Total API requests",
    unit="1"
)

request_duration = meter.create_histogram(
    "api_request_duration_seconds",
    description="API request duration",
    unit="s"
)

# Flask app
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

@app.route("/")
def index():
    """Health check endpoint."""
    with tracer.start_as_current_span("index_handler") as span:
        span.set_attribute("endpoint", "/")
        request_counter.add(1, {"endpoint": "/"})
        return jsonify({"status": "ok", "service": "embrace-poc-flask-api"})

@app.route("/api/users", methods=["GET"])
def get_users():
    """Sample API endpoint with custom instrumentation."""
    start_time = time.time()

    with tracer.start_as_current_span("get_users_handler") as span:
        span.set_attribute("endpoint", "/api/users")

        # Simulate database query
        with tracer.start_as_current_span("database_query") as db_span:
            db_span.set_attribute("db.operation", "SELECT")
            db_span.set_attribute("db.table", "users")
            time.sleep(0.1)  # Simulate DB latency

            users = [
                {"id": 1, "name": "Alice", "role": "Developer"},
                {"id": 2, "name": "Bob", "role": "DevOps Engineer"},
                {"id": 3, "name": "Carol", "role": "Solutions Engineer"}
            ]

        request_counter.add(1, {"endpoint": "/api/users"})
        duration = time.time() - start_time
        request_duration.record(duration, {"endpoint": "/api/users"})

        logger.info(f"Retrieved {len(users)} users in {duration:.3f}s")
        return jsonify({"users": users, "count": len(users)})

@app.route("/api/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """Get single user by ID."""
    start_time = time.time()

    with tracer.start_as_current_span("get_user_handler") as span:
        span.set_attribute("endpoint", f"/api/users/{user_id}")
        span.set_attribute("user.id", user_id)

        # Simulate database lookup
        with tracer.start_as_current_span("database_query") as db_span:
            db_span.set_attribute("db.operation", "SELECT")
            db_span.set_attribute("db.table", "users")
            db_span.set_attribute("db.where", f"id={user_id}")
            time.sleep(0.05)

            user = {"id": user_id, "name": f"User_{user_id}", "role": "Engineer"}

        request_counter.add(1, {"endpoint": "/api/users/:id"})
        duration = time.time() - start_time
        request_duration.record(duration, {"endpoint": "/api/users/:id"})

        return jsonify(user)

@app.route("/api/error", methods=["GET"])
def error_endpoint():
    """Endpoint that triggers an error for testing error tracking."""
    with tracer.start_as_current_span("error_handler") as span:
        span.set_attribute("endpoint", "/api/error")
        span.set_attribute("error.expected", True)

        request_counter.add(1, {"endpoint": "/api/error", "status": "error"})

        # Record exception in span
        try:
            raise ValueError("Simulated error for testing OpenTelemetry error tracking")
        except ValueError as e:
            span.record_exception(e)
            span.set_status(trace.Status(trace.StatusCode.ERROR, str(e)))
            logger.error(f"Error occurred: {e}")
            return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

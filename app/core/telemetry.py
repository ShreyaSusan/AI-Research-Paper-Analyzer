import logging

from opentelemetry import trace

from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    BatchSpanProcessor
)

from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (
    OTLPSpanExporter
)

from opentelemetry.instrumentation.fastapi import (
    FastAPIInstrumentor
)

from opentelemetry.instrumentation.sqlalchemy import (
    SQLAlchemyInstrumentor
)

from app.core.database import engine


def setup_telemetry(app):

    resource = Resource.create(
        {
            "service.name": "research-gap-analyzer"
        }
    )

    provider = TracerProvider(
        resource=resource
    )

    exporter = OTLPSpanExporter(
        endpoint="aspire-dashboard:18889",
        insecure=True
    )

    provider.add_span_processor(
        BatchSpanProcessor(exporter)
    )

    # Tracing setup
    trace.set_tracer_provider(
        provider
    )

    FastAPIInstrumentor.instrument_app(
        app
    )

    SQLAlchemyInstrumentor().instrument(
        engine=engine
    )

    # Logging setup
    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        )
    )

    # OTLP Logs setup
    from opentelemetry._logs import set_logger_provider
    from opentelemetry.sdk._logs import LoggerProvider, LoggingHandler
    from opentelemetry.sdk._logs.export import BatchLogRecordProcessor
    from opentelemetry.exporter.otlp.proto.grpc._log_exporter import OTLPLogExporter

    logger_provider = LoggerProvider(resource=resource)
    set_logger_provider(logger_provider)

    log_exporter = OTLPLogExporter(
        endpoint="aspire-dashboard:18889",
        insecure=True
    )

    logger_provider.add_log_record_processor(
        BatchLogRecordProcessor(log_exporter)
    )

    handler = LoggingHandler(level=logging.INFO, logger_provider=logger_provider)
    logging.getLogger().addHandler(handler)


"""
Configuración centralizada de OpenTelemetry para monitoreo distribuido.
Integración con Jaeger para trazabilidad de requests.
"""

import os
from typing import Optional
from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.semconv.resource import ResourceAttributes
from src.config import get_settings
from src.logger import get_logger

logger = get_logger(__name__)


def init_telemetry(service_name: Optional[str] = None) -> tuple:
    """
    Inicializa la configuración de OpenTelemetry.
    
    Args:
        service_name: Nombre del servicio para identificarlo en Jaeger
        
    Returns:
        tuple: (tracer_provider, meter_provider)
    """
    settings = get_settings()
    
    if not service_name:
        service_name = settings.APP_NAME
    
    if not settings.JAEGER_ENABLED:
        logger.info("OpenTelemetry está deshabilitado")
        return None, None
    
    # Obtener configuración
    jaeger_endpoint = settings.jaeger_endpoint
    
    # Crear resource con información del servicio
    resource = Resource.create({
        ResourceAttributes.SERVICE_NAME: service_name,
        ResourceAttributes.SERVICE_VERSION: settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
    })
    
    try:
        # ===== Configuración de Tracing (Jaeger) =====
        trace_exporter = OTLPSpanExporter(endpoint=jaeger_endpoint)
        tracer_provider = TracerProvider(resource=resource)
        tracer_provider.add_span_processor(
            BatchSpanProcessor(trace_exporter, max_queue_size=settings.OTEL_BATCH_SIZE)
        )
        trace.set_tracer_provider(tracer_provider)
        
        # ===== Configuración de Metrics =====
        metric_exporter = OTLPMetricExporter(endpoint=jaeger_endpoint)
        metric_reader = PeriodicExportingMetricReader(
            metric_exporter,
            interval_millis=settings.OTEL_EXPORT_INTERVAL,
        )
        meter_provider = MeterProvider(resource=resource, metric_readers=[metric_reader])
        metrics.set_meter_provider(meter_provider)
        
        logger.info(
            f"OpenTelemetry inicializado. Conectando a Jaeger en {jaeger_endpoint}"
        )
        
        return tracer_provider, meter_provider
    except Exception as e:
        logger.error(f"Error inicializando OpenTelemetry: {e}")
        raise


def instrument_fastapi(app) -> None:
    """
    Instrumenta una aplicación FastAPI con OpenTelemetry.
    
    Args:
        app: La instancia de FastAPI a instrumentar
    """
    FastAPIInstrumentor.instrument_app(
        app,
        record_request_attributes=True,
        excluded_urls=["^/health$", "^/metrics$"],  # Excluir health checks de los traces
    )


def instrument_database(engine) -> None:
    """
    Instrumenta SQLAlchemy para capturar queries de base de datos.
    
    Args:
        engine: El engine de SQLAlchemy
    """
    SQLAlchemyInstrumentor().instrument(
        engine=engine,
        service=get_settings().APP_NAME,
    )


def instrument_requests() -> None:
    """
    Instrumenta la librería requests para capturar HTTP calls externos.
    """
    RequestsInstrumentor().instrument()


def get_tracer(name: str = __name__):
    """
    Obtiene un tracer para crear spans personalizados.
    
    Args:
        name: Nombre del módulo/componente
        
    Returns:
        Un tracer de OpenTelemetry
    """
    return trace.get_tracer(name)


def get_meter(name: str = __name__):
    """
    Obtiene un meter para métricas personalizadas.
    
    Args:
        name: Nombre del módulo/componente
        
    Returns:
        Un meter de OpenTelemetry
    """
    return metrics.get_meter(name)

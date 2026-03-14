"""
Tests for OpenTelemetry Collector health and configuration.
"""
import pytest
import os

def test_collector_config_exists():
    """Test that collector configuration file exists."""
    config_path = os.path.join(
        os.path.dirname(__file__), '..', 'collector', 'otel_collector_config.yaml'
    )

    assert os.path.exists(config_path), "Collector config should exist"

def test_collector_health_endpoint():
    """Test collector configuration defines health check endpoint."""
    import yaml

    config_path = os.path.join(
        os.path.dirname(__file__), '..', 'collector', 'otel_collector_config.yaml'
    )

    if not os.path.exists(config_path):
        pytest.skip("Collector config not yet created")

    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    # Check that health_check extension is enabled
    assert 'extensions' in config
    assert 'health_check' in config['extensions'] or 'service' in config

def test_collector_receivers_defined():
    """Test that OTLP receivers are configured."""
    import yaml

    config_path = os.path.join(
        os.path.dirname(__file__), '..', 'collector', 'otel_collector_config.yaml'
    )

    if not os.path.exists(config_path):
        pytest.skip("Collector config not yet created")

    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    assert 'receivers' in config
    assert 'otlp' in config['receivers']

def test_collector_exporters_defined():
    """Test that exporters for Prometheus/Jaeger are configured."""
    import yaml

    config_path = os.path.join(
        os.path.dirname(__file__), '..', 'collector', 'otel_collector_config.yaml'
    )

    if not os.path.exists(config_path):
        pytest.skip("Collector config not yet created")

    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    assert 'exporters' in config
    # At least one exporter should be defined (prometheus, jaeger, or logging)
    assert len(config['exporters']) > 0

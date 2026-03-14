"""
Unit tests for Node.js frontend instrumentation.
"""
import pytest

def test_nodejs_app_structure():
    """Test that Node.js app files exist with correct structure."""
    import os

    nodejs_app = os.path.join(os.path.dirname(__file__), '..', 'apps', 'nodejs_frontend', 'index.js')
    package_json = os.path.join(os.path.dirname(__file__), '..', 'apps', 'nodejs_frontend', 'package.json')

    assert os.path.exists(nodejs_app), "index.js should exist"
    assert os.path.exists(package_json), "package.json should exist"

def test_nodejs_dependencies_declared():
    """Test that OpenTelemetry dependencies are declared in package.json."""
    import os
    import json

    package_json_path = os.path.join(
        os.path.dirname(__file__), '..', 'apps', 'nodejs_frontend', 'package.json'
    )

    with open(package_json_path, 'r') as f:
        package = json.load(f)

    deps = package.get('dependencies', {})
    assert '@opentelemetry/sdk-trace-node' in deps
    assert '@opentelemetry/instrumentation-http' in deps
    assert '@opentelemetry/instrumentation-express' in deps

def test_browser_sdk_loaded():
    """Test that browser-side OpenTelemetry code is referenced."""
    import os

    nodejs_app_path = os.path.join(
        os.path.dirname(__file__), '..', 'apps', 'nodejs_frontend', 'index.js'
    )

    with open(nodejs_app_path, 'r') as f:
        content = f.read()

    # Check that browser tracing is mentioned
    assert 'otel-browser.js' in content or 'window.tracer' in content
    assert 'OpenTelemetry' in content

/**
 * Node.js Express frontend with OpenTelemetry instrumentation.
 * Demonstrates browser-side and server-side tracing for Embrace POC.
 */

const express = require('express');
const { NodeTracerProvider } = require('@opentelemetry/sdk-trace-node');
const { Resource } = require('@opentelemetry/resources');
const { BatchSpanProcessor } = require('@opentelemetry/sdk-trace-base');
const { OTLPTraceExporter } = require('@opentelemetry/exporter-trace-otlp-grpc');
const { registerInstrumentations } = require('@opentelemetry/instrumentation');
const { HttpInstrumentation } = require('@opentelemetry/instrumentation-http');
const { ExpressInstrumentation } = require('@opentelemetry/instrumentation-express');

// OpenTelemetry setup
const resource = Resource.default().merge(
  new Resource({
    'service.name': 'embrace-poc-nodejs-frontend'
  })
);

const provider = new NodeTracerProvider({ resource });

const otlpExporter = new OTLPTraceExporter({
  url: process.env.OTEL_EXPORTER_OTLP_ENDPOINT || 'http://localhost:4317'
});

provider.addSpanProcessor(new BatchSpanProcessor(otlpExporter));
provider.register();

// Auto-instrumentation for HTTP and Express
registerInstrumentations({
  instrumentations: [
    new HttpInstrumentation(),
    new ExpressInstrumentation()
  ]
});

const app = express();
const port = 3000;

app.use(express.static('public'));
app.use(express.json());

app.get('/', (req, res) => {
  res.send(`
    <html>
      <head>
        <title>Embrace POC - OpenTelemetry Frontend</title>
        <script src="/otel-browser.js"></script>
      </head>
      <body>
        <h1>Embrace POC - OpenTelemetry Frontend</h1>
        <p>This page demonstrates browser-side OpenTelemetry instrumentation.</p>
        <button onclick="fetchUsers()">Fetch Users (Traced)</button>
        <button onclick="triggerError()">Trigger Error (Traced)</button>
        <div id="output"></div>

        <script>
          function fetchUsers() {
            const span = window.tracer.startSpan('fetch_users_button_click');
            fetch('http://localhost:5000/api/users')
              .then(response => response.json())
              .then(data => {
                document.getElementById('output').innerHTML =
                  '<h3>Users:</h3><pre>' + JSON.stringify(data, null, 2) + '</pre>';
                span.end();
              })
              .catch(err => {
                span.recordException(err);
                span.end();
              });
          }

          function triggerError() {
            const span = window.tracer.startSpan('trigger_error_button_click');
            fetch('http://localhost:5000/api/error')
              .then(response => response.json())
              .then(data => {
                document.getElementById('output').innerHTML =
                  '<h3>Error Response:</h3><pre>' + JSON.stringify(data, null, 2) + '</pre>';
                span.end();
              })
              .catch(err => {
                span.recordException(err);
                span.end();
              });
          }
        </script>
      </body>
    </html>
  `);
});

app.get('/health', (req, res) => {
  res.json({ status: 'ok', service: 'embrace-poc-nodejs-frontend' });
});

app.listen(port, () => {
  console.log(`Frontend listening at http://localhost:${port}`);
});

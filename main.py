from fastapi import FastAPI

# 1. OpenTelemetry Imports
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter

# 2. OpenTelemetry Initialization
# Set a resource to identify the service
resource = Resource(attributes={
    "service.name": "my-fastapi-service"
})

# Create a TracerProvider
provider = TracerProvider(resource=resource)

# Create a ConsoleSpanExporter to print spans to the console
console_exporter = ConsoleSpanExporter()

# Create a BatchSpanProcessor and add the exporter to it
processor = BatchSpanProcessor(console_exporter)
provider.add_span_processor(processor)

# Set the global TracerProvider
trace.set_tracer_provider(provider)

# Create the FastAPI application instance
app = FastAPI()

# 3. Apply the instrumentation to the FastAPI app
FastAPIInstrumentor.instrument_app(app)


# A simple root endpoint to generate a trace
@app.get("/")
async def read_root():
    return {"Hello": "World"}

# An example endpoint with a parameter
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
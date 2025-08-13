<img src="assets/banner.png" alt="Ajay Pundhir — AiExponent" width="100%" />

> Building responsible, enterprise-scale AI that delivers measurable business value — from governance to platforms to production.

[![Consult Now](https://img.shields.io/badge/Consult%20Now-FAD232?style=for-the-badge&logo=bolt&logoColor=004141&labelColor=004141)](https://aiexponent.com/blog/)
[![Connect on LinkedIn](https://img.shields.io/badge/Connect%20on%20LinkedIn-009292?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/ajaypundhir)
[![Visit my website](https://img.shields.io/badge/Visit%20my%20website-009292?style=for-the-badge&logo=firefox&logoColor=white)](https://aiexponent.com)

# Text NER Extraction API

A production-ready FastAPI application for Named Entity Recognition (NER) using Hugging Face models. This API provides multilingual text analysis capabilities with support for extracting persons, organizations, locations, and other named entities.

## Features

- **Multilingual NER**: Supports 9 languages including German, English, Spanish, French, Italian, Dutch, Polish, Portuguese, and Russian
- **RESTful API**: Clean, well-documented REST endpoints with OpenAPI/Swagger documentation
- **Production Ready**: Comprehensive logging, error handling, and Docker containerization
- **Batch Processing**: Support for analyzing multiple texts in a single request
- **Entity Filtering**: Extract specific entity types (persons, locations, organizations)
- **Configurable Confidence**: Adjustable confidence thresholds for entity detection

## API Endpoints

### Core Endpoints
- `GET /` - API information and documentation links
- `GET /health` - Health check endpoint
- `GET /health/ready` - Readiness probe for Kubernetes deployments

### NER Analysis
- `POST /api/v1/analyze` - Analyze single text for named entities
- `POST /api/v1/analyze/batch` - Analyze multiple texts in batch
- `GET /api/v1/supported-languages` - Get list of supported languages

### Entity Extraction
- `GET /api/v1/entities/persons` - Extract person entities
- `GET /api/v1/entities/locations` - Extract location entities
- `GET /api/v1/entities/organizations` - Extract organization entities
- `GET /api/v1/entities/{entity_type}` - Extract entities by specific type

## Quick Start

### Prerequisites

- Python 3.11+
- Docker and Docker Compose
- Hugging Face API token

### 1. Clone and Setup

```bash
git clone <repository-url>
cd text_ner_extraction
```

### 2. Environment Configuration

Copy the example environment file and configure your settings:

```bash
cp env_example.txt .env
```

Edit `.env` and add your Hugging Face API token:

```env
APP_API_TOKEN=your_huggingface_token_here
```

### 3. Run with Docker

```bash
# Build and start the container
docker-compose up --build

# Or run in background
docker-compose up -d
```

### 4. Test the API

```bash
# Run the test client
python tests/test_api.py

# Or test manually
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/supported-languages
```

### 5. Access Documentation

Open your browser and navigate to:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Usage Examples

### Analyze Single Text

```bash
curl -X POST "http://localhost:8000/api/v1/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "My name is Wolfgang and I live in Berlin. I work at Google in California.",
    "confidence_threshold": 0.5
  }'
```

### Batch Analysis

```bash
curl -X POST "http://localhost:8000/api/v1/analyze/batch" \
  -H "Content-Type: application/json" \
  -d '{
    "texts": [
      "Apple Inc. is headquartered in Cupertino, California.",
      "Barack Obama was the 44th President of the United States.",
      "The Eiffel Tower is located in Paris, France."
    ],
    "confidence_threshold": 0.5
  }'
```

### Extract Specific Entities

```bash
# Extract persons
curl "http://localhost:8000/api/v1/entities/persons?text=My name is Wolfgang and I live in Berlin&confidence_threshold=0.5"

# Extract locations
curl "http://localhost:8000/api/v1/entities/locations?text=I work at Google in California&confidence_threshold=0.5"

# Extract organizations
curl "http://localhost:8000/api/v1/entities/organizations?text=Apple and Microsoft are tech companies&confidence_threshold=0.5"
```

## Configuration

The application uses environment variables for configuration. Key settings include:

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_API_TOKEN` | - | Hugging Face API token (required) |
| `APP_HOST` | `0.0.0.0` | Server host address |
| `APP_PORT` | `8000` | Server port |
| `APP_LOG_LEVEL` | `INFO` | Logging level (DEBUG, INFO, WARNING, ERROR) |
| `APP_CONFIDENCE_THRESHOLD` | `0.5` | Default confidence threshold for entity detection |

## Development

### Local Development Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python server.py
```

### Project Structure

```
text_ner_extraction/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── routers/             # API route handlers
│   │   ├── health_router.py
│   │   └── ner_router.py
│   └── services/            # Business logic
│       └── ner_service.py
├── tests/
│   └── test_api.py          # API test client
├── utils/
│   └── logger.py            # Logging configuration
├── config.py                # Application settings
├── server.py                # Server entry point
├── requirements.txt         # Python dependencies
├── Dockerfile               # Docker configuration
├── docker-compose.yml       # Docker Compose setup
└── README.md
```

### Running Tests

```bash
# Run the test client
python tests/test_api.py

# Or test individual endpoints
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/supported-languages
```

## Deployment

### Docker Deployment

The application is containerized and ready for deployment:

```bash
# Build and run
docker-compose up --build

# Production deployment
docker-compose -f docker-compose.yml up -d
```

### Kubernetes Deployment

The application includes health checks suitable for Kubernetes:

- **Health Check**: `GET /health`
- **Readiness Probe**: `GET /health/ready`

### Environment Variables for Production

```env
APP_API_TOKEN=your_production_token
APP_LOG_LEVEL=INFO
APP_HOST=0.0.0.0
APP_PORT=8000
```

## API Response Format

### Single Text Analysis

```json
{
  "text": "My name is Wolfgang and I live in Berlin.",
  "entities": [
    {
      "text": "Wolfgang",
      "entity_group": "PER",
      "score": 0.902,
      "start": 11,
      "end": 19
    },
    {
      "text": "Berlin",
      "entity_group": "LOC",
      "score": 1.000,
      "start": 33,
      "end": 39
    }
  ],
  "processing_time": 0.245,
  "model": "Babelscape/wikineural-multilingual-ner"
}
```

### Batch Analysis

```json
{
  "results": [
    {
      "text": "Apple Inc. is headquartered in Cupertino, California.",
      "entities": [...],
      "count": 3
    }
  ],
  "total_processing_time": 0.456,
  "model": "Babelscape/wikineural-multilingual-ner"
}
```

## Supported Languages

The API supports the following languages:
- German
- English
- Spanish
- French
- Italian
- Dutch
- Polish
- Portuguese
- Russian

## Error Handling

The API provides comprehensive error handling with appropriate HTTP status codes:

- `200` - Success
- `400` - Bad Request (invalid input)
- `401` - Unauthorized (invalid API token)
- `500` - Internal Server Error
- `503` - Service Unavailable (model not ready)

## Logging

The application uses structured logging with configurable levels:

- **DEBUG** - Detailed debugging information
- **INFO** - General application information
- **WARNING** - Warning messages
- **ERROR** - Error messages

Logs are written to both console and file (if configured).

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
1. Check the API documentation at `/docs`
2. Review the logs for error details
3. Open an issue on the project repository 
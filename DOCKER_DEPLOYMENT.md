# ResolveX AI - Docker Deployment Guide

## Prerequisites
- Docker installed (https://www.docker.com/products/docker-desktop)
- Docker Compose installed (comes with Docker Desktop on Windows/Mac)
- The ResolveX AI project folder

## Quick Start

### 1. Build and Run with Docker Compose (Recommended)

```bash
# Navigate to project folder
cd "C:\Users\Zimml\Desktop\ai project"

# Build and start containers
docker-compose up --build

# Or run in background
docker-compose up -d --build
```

This will:
- Build the Docker image for the ResolveX API (Python 3.12 + all packages)
- Download spaCy model inside container
- Start the API on `http://localhost:8000`
- Start the Nginx UI on `http://localhost:80` (optional)

### 2. Test the API

Once containers are running, test endpoints:

**Test the API root:**
```bash
curl http://localhost:8000/
```

Expected response:
```json
{
  "message": "Nexa (ResolveX AI) is running. Use /ask and /teach endpoints."
}
```

**Ask a question:**
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "WiFi keeps disconnecting"}'
```

**Teach the system:**
```bash
curl -X POST http://localhost:8000/teach \
  -H "Content-Type: application/json" \
  -d '{"problem": "Printer not responding", "solution": "Restart printer and check network connection"}'
```

### 3. Access the Web UI

Open browser: `http://localhost` (Nginx serves `app/ui.html`)

### 4. View Logs

```bash
# View API logs
docker-compose logs resolvex-api -f

# View UI logs
docker-compose logs resolvex-ui -f
```

### 5. Stop Containers

```bash
docker-compose down
```

---

## Build and Run Without Docker Compose

### 1. Build Image
```bash
docker build -t resolvex-ai:latest .
```

### 2. Run Container
```bash
docker run -d \
  --name resolvex-api \
  -p 8000:8000 \
  -v "${PWD}/data:/app/data" \
  resolvex-ai:latest
```

### 3. Test
```bash
curl http://localhost:8000/
```

### 4. Stop Container
```bash
docker stop resolvex-api
docker rm resolvex-api
```

---

## Pipeline Scripts Inside Container

Run pipeline scripts inside the container to build dataset, embeddings, and FAISS index:

```bash
# If running with docker-compose (container already running)
docker-compose exec resolvex-api python pipeline/build_dataset.py
docker-compose exec resolvex-api python pipeline/build_embeddings.py
docker-compose exec resolvex-api python pipeline/train_index.py
```

Or manually inside a bash shell:
```bash
docker-compose exec resolvex-api bash
python pipeline/build_dataset.py
python pipeline/build_embeddings.py
python pipeline/train_index.py
exit
```

---

## Production Deployment

### Deploy to Render.com (Free Tier Available)
1. Push code to GitHub
2. Connect Render to GitHub
3. Create new Web Service from repository
4. Set build command: `pip install -r requirements.txt && python -m spacy download en_core_web_sm`
5. Set start command: `python -m uvicorn app.api:app --host 0.0.0.0 --port 8000`
6. Deploy

### Deploy to Railway.app
1. Push to GitHub
2. Link Railway to GitHub repo
3. Railway auto-detects Python + `requirements.txt`
4. Set start command in `Procfile`:
   ```
   web: python -m uvicorn app.api:app --host 0.0.0.0 --port $PORT
   ```
5. Deploy

### Deploy to AWS ECS/EC2
1. Push Docker image to ECR: `docker tag resolvex-ai:latest <AWS_ACCOUNT>.dkr.ecr.<REGION>.amazonaws.com/resolvex-ai:latest`
2. Push: `docker push <AWS_ACCOUNT>.dkr.ecr.<REGION>.amazonaws.com/resolvex-ai:latest`
3. Create ECS task definition pointing to ECR image
4. Run task/service

---

## Troubleshooting

**Container won't start:**
```bash
docker-compose logs resolvex-api
# Check for errors (usually missing requirements)
```

**Port 8000 already in use:**
```bash
# Use different port
docker run -p 9000:8000 resolvex-ai:latest

# Or kill existing process
lsof -i :8000
kill -9 <PID>
```

**spaCy model not found inside container:**
```bash
docker-compose exec resolvex-api python -m spacy download en_core_web_sm
```

**Data persists after container stops:**
- Data in `./data` volume is saved on host machine
- To reset: delete `data/` folder or mount different volume

---

## Environment Variables (Optional)

Add to `docker-compose.yml` or pass via `-e`:
```yaml
environment:
  - LOG_LEVEL=INFO
  - MAX_WORKERS=4
  - SIMILARITY_THRESHOLD=0.5
```

---

## Next Steps

1. Run `docker-compose up --build` to start the system
2. Test endpoints with `curl` or Postman
3. Use `/teach` endpoint to add more IT troubleshooting solutions
4. Deploy to cloud when ready (Render, Railway, AWS, etc.)

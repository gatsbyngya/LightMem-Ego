# Docker Reproduction Guide

**English** · [简体中文](DOCKER_zh.md)

## 1. Prepare the Environment

Install Docker Engine and the Docker Compose plugin (v2). Copy the example environment file before your first run:

```bash
cp deploy/.env.example .env
```

Edit `.env` with your OpenAI-compatible base URL, API key, and model names.

Images contain no secrets, user recordings, or model weights. The directory pointed to by `MODEL_DIR` is mounted read-only into containers.

## 2. Start the Web UI and Backend

```bash
docker compose up --build
```

Open <http://localhost:8080>. API requests are proxied through `/api` on the web container, so no extra CORS configuration is normally needed.

## 3. Model Services

The default template uses a remote LLM, `mock` visual embeddings, and `local` text embeddings so startup does not wait for unavailable services. To run full text and visual retrieval, supply your own model weights:

The default backend image installs CPU-only PyTorch and does not pull CUDA runtimes; GPU inference is handled by the separate model-service containers in the `models` profile.

```text
docker-data/models/
├── Qwen3-Embedding-4B/
└── VLM2Vec-V2.0/
```

Start the Compose GPU model services:

```bash
docker compose --profile models up --build
```

The `models` profile launches `vlm2vec` and `text-embedding`. When enabling them, set `EM2MEM_TEXT_EMBED_BACKEND=remote` and `EM2MEM_VISUAL_BACKEND=remote` in `.env` while keeping the corresponding Compose service URLs; `backend-workers` will reach them by Compose service name.

To also expose an NVIDIA GPU inside `backend-workers`, layer the GPU override file:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml --profile models up --build
```

This requires the NVIDIA Container Toolkit on the host and a model directory layout matching `.env`. Alternatively, skip these containers and point `EM2MEM_TEXT_EMBED_URL` or `EM2MEM_VLM2VEC_EMBED_URL` to your own remote endpoints.

ASR defaults to the Xfyun WebAPI rather than WhisperX. Provide your own `EM2MEM_XFYUN_APP_ID`, `EM2MEM_XFYUN_API_KEY`, and `EM2MEM_XFYUN_API_SECRET` in your untracked local `.env`; credentials are never baked into images or Git. Video preprocessing, rolling audio windows, realtime streams, and voice questions are all controlled by their corresponding `*_ASR_BACKEND=xfyun` settings.

The Docker image does not install WhisperX dependencies or bundle ASR weights. Without Xfyun credentials the containers still start, but audio/video tasks requiring transcription will report missing credentials. Xfyun WebAPI requires outbound HTTPS access from the host.

## 4. Live Streaming (Optional)

Start SRS only if you need RTMP/WebRTC ingest:

```bash
docker compose --profile live up --build
```

Production deployments still require HTTPS, a domain, access control, and firewall rules outside Docker.

## 5. Data Persistence

Runtime data is stored under `docker-data/`:

- `sessions/`: media, memories, and indexes
- `tasks/`: asynchronous task queues
- `tasks-aborted/`: canceled or cleaned-up task records
- `runtime/`: worker status
- `logs/`: API and worker logs
- `models/`: host-provided model weights

Removing containers does not delete these directories. Include them in your backup and privacy management policies.

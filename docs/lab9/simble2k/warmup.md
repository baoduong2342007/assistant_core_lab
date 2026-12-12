# Lab 09 · Personal Docker Pre-Flight & Warm-up (`simble2k`)

- **Date:** 2026-12-11 (`Asia/Ho_Chi_Minh`)
- **Environment:** Windows 11 + Docker Desktop (`Docker version 29.10.1, build c48360f`, `Docker Compose version v5.8.1`, Server `29.10.1 linux/x86_64`)
- **Warm-up source:** Exported `practice/hello-docker/` from `origin/lab09/baoduong2342007-warmup` (matching starter `CSC10014-at-fit-hcmus/public_materials@584e2d8`) into an external scratch directory so `practice/hello-docker/` remains untouched on `lab09/simble2k-verification` (zero merge conflict with PR #70).
- **Evidence files:** [warmup-output.txt](warmup-output.txt) · [hello-lan.png](hello-lan.png)

---

## 1. Docker Engine Pre-Flight
- `docker --version` → `Docker version 29.10.1, build c48360f`
- `docker compose version` → `Docker Compose version v5.8.1`
- `docker run --rm hello-world` → `Hello from Docker!` (confirmed Docker Desktop Linux engine is healthy).

## 2. D1–D4 Build & Two-Container Port Mapping (`hello-api:1.0`)
Commands executed from the scratch copy of `practice/hello-docker/`:
```powershell
docker build --progress=plain -t hello-api:1.0 <scratch-hello-docker>
docker run -d --rm --name simble2k-hello-8000 -p 127.0.0.1:8000:8000 hello-api:1.0
docker run -d --rm --name simble2k-hello-8001 -p 127.0.0.1:8001:8000 hello-api:1.0
curl.exe -i -sS http://127.0.0.1:8000/hello/Lan
curl.exe -i -sS http://127.0.0.1:8001/hello/Lan
docker stop simble2k-hello-8000 simble2k-hello-8001
```
- Both `simble2k-hello-8000` (`127.0.0.1:8000->8000/tcp`) and `simble2k-hello-8001` (`127.0.0.1:8001->8000/tcp`) ran simultaneously and returned HTTP `200 OK` with `{"message":"Hello, Lan!"}`.
- Browser capture at `http://127.0.0.1:8000/hello/Lan`: [hello-lan.png](hello-lan.png).

## 3. Layer Cache Experiments (`hello-api:1.1`)

| Experiment | Observed Build Behavior (`warmup-output.txt`) | Runtime Result |
|---|---|---|
| Modify greeting in `hello_api.py` (`Xin chao, Lan!`) and build `hello-api:1.1` | `[2/5] WORKDIR /app`, `[3/5] COPY requirements.txt .`, and `[4/5] RUN pip install --no-cache-dir -r requirements.txt` all reported `CACHED`; only `[5/5] COPY hello_api.py .` re-ran (`0.0s`). | HTTP `200 OK` with `{"message":"Xin chao, Lan!"}` on `127.0.0.1:8001`. |
| Rebuild `hello-api:1.1` with no file changes | Every build layer (`[2/5]` through `[5/5]`) reported `CACHED`. | Export completed in `0.1s`. |
| Append a comment line to `requirements.txt` and build `hello-api:1.1-nocache` | `[2/5] WORKDIR /app` stayed `CACHED`, while `[3/5] COPY requirements.txt .`, `[4/5] RUN pip install` (`8.4s`), and `[5/5] COPY hello_api.py .` were invalidated and re-executed. | Confirmed why `COPY requirements.txt` + `pip install` must come before `COPY src/`. |

All warm-up containers were stopped and removed (`docker ps -a --filter "name=simble2k-hello"` returned empty), leaving host ports `8000` and `8001` free for Docker Compose verification.

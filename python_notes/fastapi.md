# FastAPI — Interview Reference

Copy-pasteable, production-style snippets (FastAPI 0.110+, Pydantic v2, httpx).
Ordered from "must know" to "nice to have". Code uses the modern `Annotated` style.

**Contents**
1. [Mental model: `async def` vs `def`](#1-mental-model-async-def-vs-def)
2. [App layout + routers](#2-app-layout--routers)
3. [Request / response models](#3-request--response-models)
4. [Path, query, header, body params](#4-path-query-header-body-params)
5. [Dependency injection](#5-dependency-injection)
6. [Settings](#6-settings)
7. [Errors](#7-errors)
8. [Middleware + CORS](#8-middleware--cors)
9. [Auth](#9-auth)
10. [Database session](#10-database-session)
11. [Lifespan + shared clients](#11-lifespan--shared-clients)
12. [Background tasks, uploads, streaming](#12-background-tasks-uploads-streaming)
13. [Pagination](#13-pagination)
14. [Rate limiting](#14-rate-limiting)
15. [Calling third-party APIs](#15-calling-third-party-apis)
16. [Testing](#16-testing)
17. [Putting it together](#17-putting-it-together)
18. [Talking points + cheat sheet](#18-talking-points--cheat-sheet)

---

## 1. Mental model: `async def` vs `def`

| Handler            | Runs on                | Use when                                                        |
| ------------------ | ---------------------- | --------------------------------------------------------------- |
| `async def`        | the event loop         | everything you call is awaitable (`httpx.AsyncClient`, asyncpg) |
| `def`              | a threadpool           | you call blocking code (`requests`, sync SQLAlchemy, file I/O)  |

**The one rule:** never call blocking I/O inside `async def` — it freezes every request
on that worker. If you must, use `await run_in_threadpool(fn, ...)` (from `fastapi.concurrency`)
or make the route a plain `def`. Dependencies follow the same rule.

---

## 2. App layout + routers

```
app/
  main.py            # create app, include routers, lifespan, middleware
  config.py          # Settings
  dependencies.py    # shared Depends (db, auth, clients)
  routers/users.py   # HTTP layer only
  services/users.py  # business logic
  schemas/users.py   # Pydantic models
  models/users.py    # ORM models
```

```python
# app/routers/users.py
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
async def list_users():
    return [{"id": 1, "name": "Alice"}]
```

```python
# app/main.py
from fastapi import FastAPI
from app.routers import users

app = FastAPI(title="My API")
app.include_router(users.router)
# app.include_router(users.router, prefix="/v1")   # versioning
```

Keep routers thin: parse input → call a service → return a schema.

---

## 3. Request / response models

```python
from pydantic import BaseModel, ConfigDict, EmailStr, Field   # EmailStr needs `pip install email-validator`

class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    email: EmailStr

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)   # allow returning ORM objects
    id: int
    name: str
    email: EmailStr
```

```python
from fastapi import status

@app.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate) -> UserOut:
    return UserOut(id=123, **payload.model_dump())
```

- `response_model` filters the output: fields not in `UserOut` (e.g. `password_hash`) never leak.
- Pydantic v2 names: `model_dump()`, `model_validate()`, `model_config` (not `.dict()` / `orm_mode`).
- Partial updates: `payload.model_dump(exclude_unset=True)` for PATCH.

---

## 4. Path, query, header, body params

```python
from enum import Enum
from typing import Annotated
from fastapi import Body, Header, Path, Query

class Env(str, Enum):
    dev = "dev"
    prod = "prod"

@app.get("/config/{env}/items/{item_id}")
async def get_item(
    env: Env,                                                  # path, validated against enum
    item_id: Annotated[int, Path(ge=1)],                       # path with validation
    q: Annotated[str | None, Query(max_length=50)] = None,     # optional query
    tags: Annotated[list[str], Query()] = [],                  # ?tags=a&tags=b
    user_agent: Annotated[str | None, Header()] = None,        # header User-Agent
):
    return {"env": env, "item_id": item_id, "q": q, "tags": tags, "ua": user_agent}
```

How FastAPI decides where a param comes from:
- name appears in the path → **path**
- Pydantic model → **body**
- simple type (`int`, `str`, ...) → **query**
- `Header()`, `Cookie()`, `Body()`, `Form()`, `File()` → explicit

Invalid input automatically returns **422** with field-level errors.

---

## 5. Dependency injection

```python
from typing import Annotated
from fastapi import Depends

# plain function dependency
def get_pagination(offset: int = 0, limit: int = 20) -> dict:
    return {"offset": offset, "limit": min(limit, 100)}

# reusable type alias = less boilerplate in every route
Pagination = Annotated[dict, Depends(get_pagination)]

@app.get("/items")
async def list_items(page: Pagination):
    return page
```

```python
# yield dependency = setup/teardown per request (DB sessions, locks, spans)
async def get_resource():
    resource = await open_resource()
    try:
        yield resource
    finally:
        await resource.close()
```

```python
# dependencies can depend on dependencies; results are cached per request
def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User: ...
def require_admin(user: Annotated[User, Depends(get_current_user)]) -> User:
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admins only")
    return user

# apply to a whole router without using the value
admin_router = APIRouter(prefix="/admin", dependencies=[Depends(require_admin)])
```

Why DI matters in interviews: swappable in tests (`app.dependency_overrides`), keeps routes
free of construction logic, and gives per-request lifecycle for resources.

---

## 6. Settings

```python
# pip install pydantic-settings
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    app_name: str = "My API"
    database_url: str = "sqlite:///./app.db"
    billing_api_url: str
    billing_api_key: str          # read from env BILLING_API_KEY — never hardcode secrets

@lru_cache                        # build once, reuse everywhere
def get_settings() -> Settings:
    return Settings()

SettingsDep = Annotated[Settings, Depends(get_settings)]
```

---

## 7. Errors

```python
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    user = FAKE_DB.get(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user
```

```python
# domain exception → one central mapping to HTTP (keeps services HTTP-agnostic)
class UpstreamError(Exception):
    def __init__(self, service: str, message: str, status_code: int = 502):
        self.service, self.message, self.status_code = service, message, status_code

@app.exception_handler(UpstreamError)
async def upstream_error_handler(request: Request, exc: UpstreamError):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": "upstream_error", "service": exc.service, "message": exc.message},
    )
```

Status codes to know: 200 OK, 201 Created, 204 No Content, 400 Bad Request,
401 Unauthenticated, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Validation,
429 Too Many Requests, 500 Internal, 502 Bad Gateway (upstream failed), 503 Unavailable,
504 Gateway Timeout (upstream timed out).

---

## 8. Middleware + CORS

```python
import logging
import time
import uuid
from fastapi import Request

logger = logging.getLogger("api")

@app.middleware("http")
async def request_context(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    start = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time-ms"] = f"{duration_ms:.1f}"
    logger.info("%s %s %s %.1fms id=%s", request.method, request.url.path,
                response.status_code, duration_ms, request_id)
    return response
```

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.example.com"],   # avoid "*" together with credentials
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

⚠️ Inside `@app.middleware`, **return** a response — don't `raise HTTPException`.
Exception handlers don't catch exceptions raised in middleware, so the client gets a 500.

---

## 9. Auth

```python
# API key header
import secrets
from fastapi import Header, HTTPException, status

async def verify_api_key(
    settings: SettingsDep,                               # add `api_key: str` to Settings
    x_api_key: Annotated[str | None, Header()] = None,   # header "X-API-Key"
) -> None:
    # compare_digest = constant-time comparison (avoids timing attacks)
    if not x_api_key or not secrets.compare_digest(x_api_key, settings.api_key):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")

@app.get("/protected", dependencies=[Depends(verify_api_key)])
async def protected():
    return {"message": "Authorized"}
```

```python
# Bearer token (JWT) → current user
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")   # also adds "Authorize" in /docs

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    payload = decode_and_verify_jwt(token)   # e.g. PyJWT: jwt.decode(token, key, algorithms=["HS256"])
    if payload is None:
        raise HTTPException(
            status_code=401, detail="Invalid token", headers={"WWW-Authenticate": "Bearer"}
        )
    return await load_user(payload["sub"])

CurrentUser = Annotated[User, Depends(get_current_user)]

@app.get("/me")
async def me(user: CurrentUser):
    return user
```

---

## 10. Database session

Sync SQLAlchemy 2.x: yield a session per request and use **`def`** routes (they run in the threadpool).

```python
from collections.abc import Iterator
from sqlalchemy import create_engine, select, text
from sqlalchemy.orm import Session, sessionmaker

engine = create_engine("sqlite:///./app.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

def get_db() -> Iterator[Session]:
    with SessionLocal() as db:
        yield db

DbDep = Annotated[Session, Depends(get_db)]

@app.get("/health/db")
def db_health(db: DbDep):                         # plain def: sync DB call
    db.execute(text("SELECT 1"))                  # raw SQL needs text() in SQLAlchemy 2.x
    return {"status": "ok"}

@app.get("/users/{user_id}", response_model=UserOut)
def read_user(user_id: int, db: DbDep):
    user = db.get(UserModel, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user                                   # from_attributes=True converts the ORM object
```

Async variant: `create_async_engine("postgresql+asyncpg://...")`, `async_sessionmaker`,
`async with SessionLocal() as db: yield db`, then `await db.execute(select(...))` in `async def` routes.

---

## 11. Lifespan + shared clients

Create expensive, reusable things **once** (HTTP clients, DB pools, Redis, ML models) and close them on shutdown.

```python
from contextlib import asynccontextmanager
import httpx

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.http = httpx.AsyncClient(timeout=httpx.Timeout(5.0, connect=2.0))
    yield                                   # app serves requests here
    await app.state.http.aclose()

app = FastAPI(lifespan=lifespan)            # replaces deprecated @app.on_event("startup")

def get_http(request: Request) -> httpx.AsyncClient:
    return request.app.state.http

HttpDep = Annotated[httpx.AsyncClient, Depends(get_http)]
```

---

## 12. Background tasks, uploads, streaming

```python
from fastapi import BackgroundTasks, File, UploadFile
from fastapi.responses import StreamingResponse

# Runs after the response is sent, in the same process.
# For durable / retried / heavy work use a real queue (Celery, RQ, Arq, SQS).
@app.post("/signup", status_code=201)
async def signup(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_welcome_email, email)
    return {"message": "User created"}

@app.post("/upload")
async def upload(file: Annotated[UploadFile, File()]):   # needs `pip install python-multipart`
    size = 0
    while chunk := await file.read(1024 * 1024):          # stream in chunks; don't read huge files at once
        size += len(chunk)
    return {"filename": file.filename, "content_type": file.content_type, "size": size}

async def event_stream():
    for i in range(5):
        yield f"data: chunk-{i}\n\n"                       # server-sent events format
        await asyncio.sleep(0.2)

@app.get("/stream")
async def stream():
    return StreamingResponse(event_stream(), media_type="text/event-stream")
```

---

## 13. Pagination

```python
from pydantic import BaseModel
from sqlalchemy import func, select

class Page[T](BaseModel):          # Python 3.12 generic syntax; use Generic[T] on older versions
    items: list[T]
    offset: int
    limit: int
    total: int

@app.get("/users", response_model=Page[UserOut])
def list_users(
    db: DbDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
):
    total = db.scalar(select(func.count()).select_from(UserModel))
    rows = db.scalars(select(UserModel).order_by(UserModel.id).offset(offset).limit(limit)).all()
    return Page(items=rows, offset=offset, limit=limit, total=total)
```

Offset pagination gets slow on deep pages and skips/duplicates rows when data changes.
For large or live tables use **cursor (keyset) pagination**: `WHERE id > :last_id ORDER BY id LIMIT :n`.

---

## 14. Rate limiting

Sliding-window log, in memory (single process only — use Redis or an API gateway in production):

```python
import time
from collections import defaultdict, deque
from fastapi.responses import JSONResponse

RATE_LIMIT, WINDOW_SECONDS = 5, 60
hits: dict[str, deque[float]] = defaultdict(deque)

@app.middleware("http")
async def rate_limit(request: Request, call_next):
    key = request.client.host if request.client else "unknown"
    now = time.monotonic()
    q = hits[key]
    while q and now - q[0] >= WINDOW_SECONDS:     # drop timestamps outside the window
        q.popleft()
    if len(q) >= RATE_LIMIT:
        retry_after = int(WINDOW_SECONDS - (now - q[0])) + 1
        return JSONResponse(                      # return, don't raise, inside middleware
            status_code=429,
            content={"detail": "Rate limit exceeded"},
            headers={"Retry-After": str(retry_after)},
        )
    q.append(now)
    return await call_next(request)
```

Talking points: token bucket (allows bursts) vs fixed window (cheap, edge spikes) vs sliding
window; key by API key/user rather than IP; Redis `INCR` + `EXPIRE` or a Lua script for atomicity.

---

## 15. Calling third-party APIs

This comes up a lot. What interviewers look for:

- use `httpx.AsyncClient` (not blocking `requests`) in async code
- **reuse one client** (connection pooling): create it in lifespan (§11)
- always set **timeouts**
- map upstream failures to **502 / 504**, never leak raw upstream errors
- retry only **idempotent** calls, with backoff + jitter
- run independent calls **in parallel**
- hide the transport behind a **service class**

### Service class (the pattern to reach for)

```python
import asyncio
import random
import httpx

class BillingClient:
    def __init__(self, http: httpx.AsyncClient, base_url: str, api_key: str):
        self.http = http
        self.base_url = base_url.rstrip("/")
        self.headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}

    async def _request(self, method: str, path: str, *, retries: int = 0, **kwargs) -> dict:
        headers = {**self.headers, **kwargs.pop("headers", {})}
        for attempt in range(retries + 1):
            try:
                resp = await self.http.request(
                    method, f"{self.base_url}{path}", headers=headers, **kwargs
                )
                if resp.status_code >= 500 and attempt < retries:
                    raise httpx.HTTPStatusError("server error", request=resp.request, response=resp)
                resp.raise_for_status()
                return resp.json()
            except httpx.TimeoutException as exc:
                if attempt == retries:
                    raise UpstreamError("billing", "timed out", status_code=504) from exc
            except httpx.HTTPStatusError as exc:
                code = exc.response.status_code
                if code < 500 or attempt == retries:      # 4xx: our fault, don't retry
                    raise UpstreamError("billing", f"upstream returned {code}") from exc
            except httpx.RequestError as exc:             # DNS, connection refused, ...
                if attempt == retries:
                    raise UpstreamError("billing", "unreachable") from exc
            # exponential backoff with full jitter: 0..(0.2 * 2^attempt) seconds
            await asyncio.sleep(random.uniform(0, 0.2 * 2**attempt))
        raise AssertionError("unreachable")

    async def get_invoice(self, invoice_id: str) -> dict:
        return await self._request("GET", f"/invoices/{invoice_id}", retries=2)   # idempotent

    async def create_charge(self, amount_cents: int, idempotency_key: str) -> dict:
        # POST is not idempotent: no retries unless the API supports idempotency keys
        return await self._request(
            "POST", "/charges",
            json={"amount": amount_cents},
            headers={"Idempotency-Key": idempotency_key},
        )
```

(`UpstreamError` and its handler are in §7.)

```python
def get_billing(http: HttpDep, settings: SettingsDep) -> BillingClient:
    return BillingClient(http, settings.billing_api_url, settings.billing_api_key)

BillingDep = Annotated[BillingClient, Depends(get_billing)]

@app.get("/invoices/{invoice_id}")
async def get_invoice(invoice_id: str, billing: BillingDep):
    return await billing.get_invoice(invoice_id)
```

### Parallel calls

```python
@app.get("/dashboard")
async def dashboard(http: HttpDep):
    users, orders = await asyncio.gather(
        http.get("https://example.com/users"),
        http.get("https://example.com/orders"),
    )
    for r in (users, orders):
        r.raise_for_status()
    return {"users": users.json(), "orders": orders.json()}
```

Latency becomes `max(calls)` instead of `sum(calls)`. Use `return_exceptions=True` for partial
results, `asyncio.Semaphore` to cap concurrency, and `asyncio.timeout(...)` for an overall deadline.

Production extras: circuit breaker, structured logs + tracing with the request ID propagated
downstream, metrics on upstream latency and error rates, caching for slow read-heavy endpoints.

---

## 16. Testing

```python
# pip install pytest httpx
from fastapi.testclient import TestClient
from app.main import app, get_billing

class FakeBilling:
    async def get_invoice(self, invoice_id: str) -> dict:
        return {"id": invoice_id, "amount": 100}

def test_get_invoice():
    app.dependency_overrides[get_billing] = lambda: FakeBilling()   # swap the dependency
    try:
        with TestClient(app) as client:                             # `with` runs lifespan
            resp = client.get("/invoices/inv_1")
        assert resp.status_code == 200
        assert resp.json() == {"id": "inv_1", "amount": 100}
    finally:
        app.dependency_overrides.clear()

def test_validation_error():
    with TestClient(app) as client:
        assert client.get("/config/staging/items/1").status_code == 422
```

For the upstream HTTP layer itself, mock with `respx` or `httpx.MockTransport`:

```python
transport = httpx.MockTransport(lambda req: httpx.Response(503))
client = BillingClient(httpx.AsyncClient(transport=transport), "https://billing", "key")
```

Note: recent Starlette releases print a deprecation warning about the `httpx` backend of
`TestClient`; follow the install hint in the warning.

---

## 17. Putting it together

A complete, runnable app (`uvicorn main:app --reload`, then open `/docs`):

```python
import asyncio
from contextlib import asynccontextmanager
from typing import Annotated

import httpx
from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse


class UpstreamError(Exception):
    def __init__(self, service: str, message: str, status_code: int = 502):
        self.service, self.message, self.status_code = service, message, status_code


class UserService:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self, http: httpx.AsyncClient):
        self.http = http

    async def get_user(self, user_id: int) -> dict:
        try:
            resp = await self.http.get(f"{self.BASE_URL}/users/{user_id}")
            resp.raise_for_status()
            return resp.json()
        except httpx.TimeoutException as exc:
            raise UpstreamError("users", "timed out", 504) from exc
        except httpx.HTTPStatusError as exc:
            code = exc.response.status_code
            raise UpstreamError("users", f"returned {code}", 404 if code == 404 else 502) from exc
        except httpx.RequestError as exc:
            raise UpstreamError("users", "unreachable") from exc

    async def get_users(self, ids: list[int]) -> list[dict]:
        return list(await asyncio.gather(*(self.get_user(i) for i in ids)))


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.http = httpx.AsyncClient(timeout=httpx.Timeout(5.0, connect=2.0))
    yield
    await app.state.http.aclose()


app = FastAPI(lifespan=lifespan)


@app.exception_handler(UpstreamError)
async def upstream_error_handler(request: Request, exc: UpstreamError):
    return JSONResponse(status_code=exc.status_code,
                        content={"service": exc.service, "message": exc.message})


def get_user_service(request: Request) -> UserService:
    return UserService(request.app.state.http)

UserServiceDep = Annotated[UserService, Depends(get_user_service)]


@app.get("/users/{user_id}")
async def get_user(user_id: int, svc: UserServiceDep):
    return await svc.get_user(user_id)


@app.get("/users")
async def get_users(svc: UserServiceDep, ids: str = "1,2,3"):
    return await svc.get_users([int(i) for i in ids.split(",")])
```

---

## 18. Talking points + cheat sheet

**If you only memorize 10 things**
1. Pydantic request/response models + `response_model`
2. `Depends` / `Annotated` aliases, `yield` dependencies
3. `APIRouter` + thin routers / service layer
4. `HTTPException` + custom exception handlers
5. `async def` vs `def` — never block the event loop
6. DB session per request via a dependency
7. Lifespan for shared clients
8. `httpx.AsyncClient` with timeouts, error mapping (502/504)
9. `asyncio.gather` for parallel upstream calls
10. `TestClient` + `dependency_overrides`

**Scaling / production answers**
- Run with `uvicorn` workers or `gunicorn -k uvicorn.workers.UvicornWorker`; one event loop per worker.
- State in memory (caches, rate limits) is per-worker → move to Redis.
- Health checks: `/healthz` (process alive) vs `/readyz` (dependencies reachable).
- Observability: structured logs, request IDs, OpenTelemetry tracing, Prometheus metrics.
- Security: secrets from env, CORS allowlist, input validation (free with Pydantic), auth via dependencies.

```python
@app.get("/x")                                    # route
async def route(): ...

Dep = Annotated[Service, Depends(get_service)]    # dependency alias
async def route(svc: Dep): ...

raise HTTPException(404, "Not found")             # error

app = FastAPI(lifespan=lifespan)                  # startup/shutdown

resp = await client.get(url); resp.raise_for_status()   # upstream call

a, b = await asyncio.gather(f(), g())             # parallel I/O

app.dependency_overrides[get_service] = lambda: Fake()  # testing
```

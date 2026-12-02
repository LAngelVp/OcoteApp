import json
from urllib.parse import urlsplit
from zoneinfo import available_timezones

from fastapi import APIRouter, FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.errors import (
    CommandError,
    JsonLimitMiddleware,
    RequestContextMiddleware,
    install_error_handlers,
    problem,
)
from app.schemas.installation import Connection, Install, LocalInstall, PortableLocal
from app.services.installation import HEAD, Setup

closed_router = APIRouter()


@closed_router.get("/api/v1/setup-mode", include_in_schema=False)
def runtime_mode():
    return {"mode": "runtime"}


@closed_router.api_route(
    "/api/v1/setup/{path:path}", methods=["GET", "POST", "PUT", "DELETE"], include_in_schema=False
)
def sealed_runtime(path: str):
    raise CommandError(403, "SETUP_SEALED")


class RuntimeDispatch:
    def __init__(self, app, state):
        self.app, self.state = app, state

    async def __call__(self, scope, receive, send):
        target = (
            self.state.runtime
            if (
                scope["type"] == "http"
                and scope["path"].startswith("/api/")
                and self.state.runtime is not None
            )
            else self.app
        )
        await target(scope, receive, send)


def create_setup_app(setup: Setup) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    app.state.runtime = None
    app.add_middleware(JsonLimitMiddleware)
    app.add_middleware(RequestContextMiddleware)
    app.add_middleware(RuntimeDispatch, state=app.state)
    install_error_handlers(app)

    @app.exception_handler(RequestValidationError)
    async def setup_validation_error(request: Request, exc: RequestValidationError):
        response = problem(request, 422, "VALIDATION_ERROR", "Invalid setup parameters.")
        payload = json.loads(response.body)
        allowed = {
            "local", "connection", "admin", "mode", "host", "approved_address", "port",
            "database", "runtime_role", "migrator_role", "runtime_password", "migrator_password",
            "postgres_password", "sslmode", "ca_pem", "data_directory", "display_name", "email",
            "password", "role", "department_id", "is_active", "reason", "organization_timezone",
            "test_id",
        }
        payload["field_errors"] = []
        for error in exc.errors()[:32]:
            path = list(error["loc"][1:])
            if all(part in allowed for part in path):
                payload["field_errors"].append({"path": path, "rule": error["type"]})
        return JSONResponse(payload, status_code=422, media_type="application/problem+json")

    @app.get("/api/v1/setup-mode", include_in_schema=False)
    def setup_mode(request: Request):
        if request.client is None or request.client.host not in {"127.0.0.1", "::1"}:
            raise CommandError(403, "SETUP_LOOPBACK_REQUIRED")
        return {"mode": "runtime" if app.state.runtime is not None else "setup"}

    def authorize(request, *, require_pair=True):
        if request.client is None or request.client.host not in {"127.0.0.1", "::1"}:
            raise CommandError(403, "SETUP_LOOPBACK_REQUIRED")
        origin = request.headers.get("Origin")
        if not origin and request.method == "GET":
            referer = urlsplit(request.headers.get("Referer", ""))
            origin = f"{referer.scheme}://{referer.netloc}"
        setup.authorize(request.headers.get("X-Setup-Code"), origin, require_pair=require_pair)

    @app.get("/api/v1/setup/status")
    def status(request: Request):
        authorize(request, require_pair=False)
        return {"state": "prepared", "head": HEAD,
            "local_portable_available": (setup.portable_directory / "bin/initdb.exe").is_file(),
            "local_data_directory": "postgres-data", "timezones": sorted(available_timezones())}

    @app.post("/api/v1/setup/pair")
    def pair(request: Request):
        with setup.lock:
            authorize(request, require_pair=False)
            return {**setup.pair(), "head": HEAD,
                    "local_portable_available": (
                        setup.portable_directory / "bin/initdb.exe"
                    ).is_file(),
                    "local_data_directory": "postgres-data",
                    "timezones": sorted(available_timezones())}

    @app.post("/api/v1/setup/connection-tests")
    def test(body: Connection, request: Request):
        with setup.lock:
            authorize(request)
            return setup.test(body)

    @app.post("/api/v1/setup/local-checks")
    def local_check(body: PortableLocal, request: Request):
        with setup.lock:
            authorize(request)
            return setup.local_check(body)

    def complete_install(body, request, method):
        if not setup.lock.acquire(blocking=False):
            raise CommandError(409, "SETUP_BUSY")
        try:
            authorize(request)
            result = method(body, request)
            activate = getattr(app.state, "activate_runtime", None)
            if activate is not None:
                app.state.runtime = activate()
            return result
        finally:
            setup.lock.release()

    @app.post("/api/v1/setup/local-install")
    def local_install(body: LocalInstall, request: Request):
        return complete_install(body, request, setup.install_local)

    @app.post("/api/v1/setup/install")
    def install(body: Install, request: Request):
        return complete_install(body, request, setup.install)

    return app

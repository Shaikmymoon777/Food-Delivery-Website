from fastapi import FastAPI

messages = []

class IntegrationNotConfiguredError(Exception):
    pass

def record(kind: str, recipient: str, message: str, **kwargs):
    messages.append({
        "kind": kind,
        "recipient": recipient,
        "message": message,
        **kwargs
    })

def require_config(kind: str, env_var: str):
    import os
    if not os.getenv(env_var):
        raise IntegrationNotConfiguredError(f"Missing {env_var} for {kind}")

def mount_test_routes(app: FastAPI):
    @app.get("/api/_test/outbox")
    def get_outbox():
        return messages

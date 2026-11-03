"""Entry point: ``python -m app`` starts uvicorn on 0.0.0.0:$PORT."""

import os

import uvicorn


def main() -> None:
    port = int(os.environ.get("PORT", "8000"))
    # 0.0.0.0, not 127.0.0.1: inside a container, loopback is unreachable from the host.
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, proxy_headers=True)


if __name__ == "__main__":
    main()

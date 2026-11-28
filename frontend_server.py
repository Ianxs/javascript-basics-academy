"""Local static server that exposes only the browser application assets."""

from __future__ import annotations

import argparse
import posixpath
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit


PROJECT_ROOT = Path(__file__).resolve().parent

ALLOWED_EXTENSIONS = {
    "/css/": {".css"},
    "/js/": {".js"},
    "/data/": {".js", ".json"},
    "/assets/": {
        ".avif",
        ".gif",
        ".ico",
        ".jpeg",
        ".jpg",
        ".mp4",
        ".ogg",
        ".otf",
        ".png",
        ".svg",
        ".ttf",
        ".wav",
        ".webm",
        ".webp",
        ".woff",
        ".woff2",
    },
}


def normalize_request_path(request_target: str) -> str | None:
    """Return a normalized URL path, or None for malformed/traversal paths."""
    path = urlsplit(request_target).path

    # Repeated decoding catches double-encoded traversal attempts while keeping
    # normal percent-encoded filenames usable.
    for _ in range(3):
        decoded = unquote(path)
        if decoded == path:
            break
        path = decoded

    path = path.replace("\\", "/")
    if "\x00" in path or any(part in {".", ".."} for part in path.split("/")):
        return None

    normalized = posixpath.normpath("/" + path.lstrip("/"))
    return "/index.html" if normalized == "/" else normalized


def is_allowed_frontend_path(path: str) -> bool:
    if path == "/index.html":
        return True

    suffix = Path(path).suffix.lower()
    return any(
        path.startswith(prefix) and suffix in extensions
        for prefix, extensions in ALLOWED_EXTENSIONS.items()
    )


class FrontendRequestHandler(SimpleHTTPRequestHandler):
    """Serve an explicit frontend allowlist without directory listings."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    def send_head(self):
        safe_path = normalize_request_path(self.path)
        if safe_path is None or not is_allowed_frontend_path(safe_path):
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return None

        original_path = self.path
        self.path = safe_path
        try:
            target = Path(self.translate_path(safe_path)).resolve()
            if not target.is_relative_to(PROJECT_ROOT) or not target.is_file():
                self.send_error(HTTPStatus.NOT_FOUND, "File not found")
                return None
            return super().send_head()
        finally:
            self.path = original_path

    def end_headers(self) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "same-origin")
        super().end_headers()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="interface to bind (default: 127.0.0.1)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8080,
        help="TCP port to bind (default: 8080)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    server = ThreadingHTTPServer((args.host, args.port), FrontendRequestHandler)
    print(f"Serving frontend at http://{args.host}:{args.port}")
    print("Only index.html and allowlisted frontend assets are accessible.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

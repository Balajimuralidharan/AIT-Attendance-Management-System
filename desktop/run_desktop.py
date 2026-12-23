import sys
import time
import json
import base64
import subprocess
import threading
import urllib.request
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import webview


# Application folders
if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys._MEIPASS)
else:
    BASE_DIR = Path(__file__).resolve().parent.parent


BACKEND_EXE = (
    BASE_DIR / "backend" / "AttendAIBackend" / "AttendAIBackend.exe"
)

FRONTEND_DIST = BASE_DIR / "frontend" / "dist"

API_URL = "http://127.0.0.1:8000"
FRONTEND_URL = "http://127.0.0.1:5173"

backend_process = None
frontend_server = None

backend_started_by_app = False
frontend_started_by_app = False


class DownloadAPI:
    """Native file-saving bridge used by the React frontend."""

    def save_file(self, filename, base64_data):
        safe_filename = Path(str(filename)).name

        if not safe_filename or safe_filename in {".", ".."}:
            raise ValueError("Invalid report filename.")

        if not base64_data:
            raise ValueError("The report file is empty.")

        file_bytes = base64.b64decode(base64_data, validate=True)

        downloads_dir = Path.home() / "Downloads"
        downloads_dir.mkdir(parents=True, exist_ok=True)

        destination = downloads_dir / safe_filename
        destination.write_bytes(file_bytes)

        if not destination.is_file() or destination.stat().st_size == 0:
            raise OSError("Windows did not save the report file.")

        return str(destination)


def backend_is_ready():
    try:
        with urllib.request.urlopen(
            API_URL + "/health", timeout=2
        ) as response:

            if response.status == 200:
                result = json.loads(
                    response.read().decode("utf-8")
                )

                return (
                    result.get("status") == "ok"
                    and result.get("database") == "connected"
                )

    except Exception:
        pass

    return False


def frontend_is_ready():
    try:
        with urllib.request.urlopen(
            FRONTEND_URL, timeout=2
        ) as response:
            return response.status == 200

    except Exception:
        return False


def start_backend():
    global backend_process, backend_started_by_app

    if backend_is_ready():
        print("Existing backend is already ready.")
        return

    if not BACKEND_EXE.exists():
        raise RuntimeError(
            f"Packaged backend not found: {BACKEND_EXE}"
        )

    print("Starting packaged AttendAI backend...")

    backend_process = subprocess.Popen(
        [str(BACKEND_EXE)],
        cwd=str(BACKEND_EXE.parent),
        creationflags=getattr(
            subprocess, "CREATE_NO_WINDOW", 0
        ),
    )

    backend_started_by_app = True

    for _ in range(60):

        if backend_process.poll() is not None:
            raise RuntimeError(
                "Packaged backend stopped unexpectedly. "
                "Check MySQL and backend/.env."
            )

        if backend_is_ready():
            print("Backend and MySQL are ready.")
            return

        time.sleep(1)

    raise RuntimeError(
        "Backend startup timed out. "
        "Check MySQL and backend/.env."
    )


def start_frontend():
    global frontend_server, frontend_started_by_app

    if frontend_is_ready():
        print("Existing frontend server is already ready.")
        return

    if not FRONTEND_DIST.exists():
        raise RuntimeError(
            f"Frontend build not found: {FRONTEND_DIST}"
        )

    handler = partial(
        SimpleHTTPRequestHandler,
        directory=str(FRONTEND_DIST),
    )

    try:
        frontend_server = ThreadingHTTPServer(
            ("127.0.0.1", 5173),
            handler,
        )

    except OSError as error:
        raise RuntimeError(
            f"Could not start frontend server on port 5173: {error}"
        )

    frontend_server.daemon_threads = True

    threading.Thread(
        target=frontend_server.serve_forever,
        daemon=True,
    ).start()

    frontend_started_by_app = True

    for _ in range(20):

        if frontend_is_ready():
            print("Frontend is ready.")
            return

        time.sleep(0.5)

    raise RuntimeError("Frontend server failed to start.")


def start_services():
    start_backend()
    start_frontend()


def stop_services():
    global backend_process, frontend_server

    if frontend_server and frontend_started_by_app:
        frontend_server.shutdown()
        frontend_server.server_close()

    if (
        backend_process
        and backend_started_by_app
        and backend_process.poll() is None
    ):
        backend_process.terminate()

        try:
            backend_process.wait(timeout=5)

        except subprocess.TimeoutExpired:
            backend_process.kill()


if __name__ == "__main__":

    try:
        start_services()

        print("Opening AttendAI desktop application...")

        webview.create_window(
            "AttendAI - Student Attendance Management",
            FRONTEND_URL,
            width=1440,
            height=900,
            min_size=(1000, 650),
            js_api=DownloadAPI(),
        )

        webview.start()

    except Exception as error:
        print(f"Desktop application error: {error}")

        try:
            import tkinter as tk
            from tkinter import messagebox

            root = tk.Tk()
            root.withdraw()

            messagebox.showerror(
                "AttendAI Startup Error",
                str(error),
            )

            root.destroy()

        except Exception:
            pass

    finally:
        stop_services()

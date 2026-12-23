"""Optional local Tesseract adapter with Linux process/resource limits.

No binary or traineddata is installed by this module. Only PNG/JPEG inputs are
accepted. Tesseract language code 'mar' is Marathi, not Marwari.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import resource
import shutil
import subprocess
import tempfile
from typing import Any

_ALLOWED_LANGUAGES = {"eng", "hin", "mar"}
_ALLOWED_SUFFIXES = {".png", ".jpg", ".jpeg"}


def _positive_int(name: str, value: Any, maximum: int) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or not 0 < value <= maximum:
        raise ValueError(f"{name} must be an integer between 1 and {maximum}")


def _limits(cpu_seconds: int, memory_bytes: int, output_bytes: int, open_files: int):
    def apply() -> None:
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_seconds, cpu_seconds))
        resource.setrlimit(resource.RLIMIT_AS, (memory_bytes, memory_bytes))
        resource.setrlimit(resource.RLIMIT_FSIZE, (output_bytes, output_bytes))
        resource.setrlimit(resource.RLIMIT_NOFILE, (open_files, open_files))
    return apply


def _minimal_env(executable: str) -> dict[str, str]:
    env = {"PATH": str(Path(executable).parent) + ":/usr/bin:/bin", "LANG": "C.UTF-8"}
    tessdata = os.environ.get("TESSDATA_PREFIX")
    if tessdata:
        env["TESSDATA_PREFIX"] = tessdata
    return env


def run_tesseract_ocr(
    image_path: str | Path,
    *,
    languages: tuple[str, ...] = ("eng", "hin"),
    executable: str | None = None,
    timeout_seconds: int = 15,
    max_image_bytes: int = 10 * 1024 * 1024,
    max_output_bytes: int = 1024 * 1024,
    memory_bytes: int = 1024 * 1024 * 1024,
) -> dict[str, Any]:
    """Run local Tesseract without a shell and return untrusted text for review."""
    if not os.name == "posix" or not Path("/proc").exists():
        raise RuntimeError("bounded Tesseract execution currently requires Linux")
    _positive_int("timeout_seconds", timeout_seconds, 60)
    _positive_int("max_image_bytes", max_image_bytes, 100 * 1024 * 1024)
    _positive_int("max_output_bytes", max_output_bytes, 10 * 1024 * 1024)
    _positive_int("memory_bytes", memory_bytes, 4 * 1024 * 1024 * 1024)
    if not isinstance(languages, tuple) or not languages:
        raise ValueError("languages must be a non-empty tuple")
    if any(not isinstance(language, str) or language not in _ALLOWED_LANGUAGES
           for language in languages):
        raise ValueError("supported Tesseract languages are eng, hin and mar (Marathi, not Marwari)")
    if len(set(languages)) != len(languages):
        raise ValueError("languages must not contain duplicates")

    source = Path(image_path).resolve(strict=True)
    if not source.is_file() or source.suffix.lower() not in _ALLOWED_SUFFIXES:
        raise ValueError("input must be a local PNG or JPEG image")
    size = source.stat().st_size
    if size <= 0 or size > max_image_bytes:
        raise ValueError("image is empty or exceeds configured size limit")

    binary = executable or shutil.which("tesseract")
    if not binary:
        raise FileNotFoundError("Tesseract executable is not installed")
    binary_path = str(Path(binary).resolve(strict=True))
    if not os.access(binary_path, os.X_OK):
        raise ValueError("Tesseract executable is not executable")
    env = _minimal_env(binary_path)

    version = subprocess.run(
        [binary_path, "--version"], stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        timeout=min(timeout_seconds, 10), check=False, close_fds=True, env=env,
    )
    if version.returncode != 0:
        raise RuntimeError("Tesseract version check failed")
    version_text = version.stdout.decode("utf-8", errors="replace").splitlines()
    engine_version = version_text[0][:120] if version_text else "unknown"

    language_result = subprocess.run(
        [binary_path, "--list-langs"], stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        timeout=min(timeout_seconds, 10), check=False, close_fds=True, env=env,
    )
    if language_result.returncode != 0:
        raise RuntimeError("Tesseract language inventory check failed")
    available = {
        line.strip() for line in language_result.stdout.decode("utf-8", errors="replace").splitlines()
        if line.strip() in _ALLOWED_LANGUAGES
    }
    missing = sorted(set(languages) - available)
    if missing:
        raise ValueError("requested Tesseract language data are not installed: " + ", ".join(missing))

    digest = hashlib.sha256()
    with source.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)

    with tempfile.TemporaryDirectory(prefix="varta-tesseract-") as temporary:
        output_path = Path(temporary) / "ocr.txt"
        with output_path.open("wb") as output:
            try:
                result = subprocess.run(
                    [
                        binary_path, str(source), "stdout",
                        "-l", "+".join(languages), "--oem", "1", "--psm", "6",
                    ],
                    stdin=subprocess.DEVNULL,
                    stdout=output,
                    stderr=subprocess.DEVNULL,
                    timeout=timeout_seconds,
                    check=False,
                    close_fds=True,
                    env=env,
                    preexec_fn=_limits(
                        timeout_seconds, memory_bytes, max_output_bytes, 32
                    ),
                )
            except subprocess.TimeoutExpired as exc:
                raise TimeoutError("Tesseract OCR exceeded wall-clock limit") from exc
        output_size = output_path.stat().st_size
        if output_size > max_output_bytes:
            raise ValueError("Tesseract OCR output exceeds configured size limit")
        if result.returncode != 0:
            raise RuntimeError("Tesseract OCR process failed or hit a resource limit")
        text = output_path.read_text(encoding="utf-8", errors="replace")
    return {
        "text": text,
        "image_sha256": digest.hexdigest(),
        "engine_version": engine_version,
        "languages": list(languages),
        "review_status": "needs_review",
        "content_kind": "extracted_text",
        "warning": (
            "OCR text is untrusted candidate evidence and requires page/image review. "
            "Tesseract mar is Marathi, not Marwari."
        ),
    }

"""One-shot Linux PDF extraction worker with OS resource limits.

This worker is deliberately not a network sandbox or a complete syscall sandbox.
Run only in the dedicated CI/local sandbox environment described in the docs.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import resource
import sys


def main() -> int:
    if len(sys.argv) != 2:
        return 64
    config = json.loads(sys.argv[1])
    limits = config["limits"]
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    resource.setrlimit(resource.RLIMIT_CPU, (limits["cpu_seconds"], limits["cpu_seconds"]))
    resource.setrlimit(resource.RLIMIT_AS, (limits["memory_bytes"], limits["memory_bytes"]))
    resource.setrlimit(resource.RLIMIT_FSIZE, (limits["output_bytes"], limits["output_bytes"]))
    resource.setrlimit(resource.RLIMIT_NOFILE, (limits["open_files"], limits["open_files"]))

    repository_root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(repository_root))
    from tools.varta_research.document_extract import extract_pdf_pages, write_jsonl

    try:
        rows = extract_pdf_pages(
            config["source_path"],
            **config["source_metadata"],
            max_file_bytes=limits["input_bytes"],
            max_pages=limits["pages"],
            max_page_text_chars=limits["page_text_chars"],
        )
        write_jsonl(rows, config["output_path"])
        return 0
    except Exception as exc:
        error_path = Path(config["error_path"])
        error_path.write_text(
            json.dumps({"error_type": type(exc).__name__, "message": str(exc)}),
            encoding="utf-8",
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Compatibility entrypoint; extract the complete repository to use Monitor."""
import runpy
import sys
from pathlib import Path


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[2] / "company-agent-kit/tools/monitor/monitor.py"
    if not target.is_file():
        print("error: Không tìm thấy Monitor dùng chung trong company-agent-kit/tools/monitor/.")
        print("help: Giải nén toàn bộ repo; giữ workday-toolkit và company-agent-kit cùng cấp.")
        sys.exit(1)
    # run_path supplies the canonical __file__ and argv[0]; leave cwd and env alone.
    runpy.run_path(str(target), run_name="__main__")

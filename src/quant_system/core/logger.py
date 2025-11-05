import json
from pathlib import Path
from typing import Any


class JsonLogger:
    def __init__(self, base_dir: Path) -> None:
        self.base_dir = base_dir
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def log(self, filename: str, record: Any) -> None:
        path = self.base_dir / filename
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
from pathlib import Path

from dataclasses import dataclass

@dataclass
class Paths:
    app_dir: Path

    @property
    def config_path(self) -> Path:
        return self.app_dir / "config"

    @property
    def config_file(self) -> Path:
        return self.config_path / "config.json"

    @property
    def logging_config_file(self) -> Path:
        return self.config_path / "logging.json"

    @property
    def log_path(self):
        return self.app_dir / "log"


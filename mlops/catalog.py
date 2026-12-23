"""Model catalog: the single record of which models exist and which one is live.

Author: Rajib Dash
"""
import json
from dataclasses import asdict
from pathlib import Path

from .model import Model

ALLOWED = {"candidate": {"shadow", "rejected"}, "shadow": {"live", "rejected"},
           "live": {"retired"}, "rejected": set(), "retired": set()}


class Catalog:
    """Stores models, enforces the order of life cycle stages and saves everything as JSON."""

    def __init__(self, path):
        """Open the catalog.

        Args:
            path: JSON file to use. It is loaded if it exists and created on the first save.
        """
        self.path = Path(path)
        self.models = {}
        if self.path.exists():
            for row in json.loads(self.path.read_text())["models"]:
                expected = row.pop("fingerprint")
                model = Model(**row)
                if model.fingerprint() != expected:
                    raise ValueError(f"model {model.version} was changed outside the catalog")
                self.models[model.version] = model

    def add(self, model):
        """Register a new model. A version can never be overwritten."""
        if model.version in self.models:
            raise ValueError(f"version {model.version} already exists")
        self.models[model.version] = model
        self.save()

    def move(self, version, stage):
        """Move a model to its next stage.

        Making a model live retires the previous live model, so at most one is ever live.
        Steps that skip a stage, such as candidate to live, raise ValueError.
        """
        model = self.models[version]
        if stage not in ALLOWED[model.stage]:
            raise ValueError(f"{version} cannot move from {model.stage} to {stage}")
        if stage == "live" and self.live():
            self.live().stage = "retired"
        model.stage = stage
        self.save()

    def find(self, stage):
        """Return the first model in the given stage, or None."""
        return next((m for m in self.models.values() if m.stage == stage), None)

    def live(self):
        """Return the model currently in use, or None."""
        return self.find("live")

    def save(self):
        """Write the catalog to disk, with a fingerprint for each model."""
        rows = [{**asdict(m), "fingerprint": m.fingerprint()} for m in self.models.values()]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({"author": "Rajib Dash", "models": rows}, indent=1))

"""Core Deft contracts for runtime validation and workflow phase modeling."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import os
from typing import Mapping


class RuntimeEnvironment(StrEnum):
    """Supported runtime environments for Deft-based operations."""

    LOCAL = "local"
    STAGING = "staging"
    PRODUCTION = "production"


class LifecyclePhase(StrEnum):
    """High-level lifecycle phases used by Deft workflows."""

    SETUP = "setup"
    VALIDATE = "validate"
    RUN = "run"
    DEPLOY = "deploy"


@dataclass(frozen=True, slots=True)
class DeftContract:
    """Declarative runtime contract for required environment configuration."""

    required_env_vars: tuple[str, ...] = (
        "GEMINI_API_KEY",
        "GOOGLE_SHEETS_CREDENTIALS",
        "GOOGLE_SHEET_ID",
    )
    default_environment: RuntimeEnvironment = RuntimeEnvironment.LOCAL

    def missing_env_vars(self, env: Mapping[str, str] | None = None) -> tuple[str, ...]:
        """Return environment variables that are required but currently unset."""
        source = env if env is not None else os.environ
        return tuple(var for var in self.required_env_vars if not source.get(var))

    def validate(self, env: Mapping[str, str] | None = None) -> None:
        """Raise ValueError when one or more required environment variables are missing."""
        missing = self.missing_env_vars(env=env)
        if missing:
            names = ", ".join(missing)
            raise ValueError(f"Missing required environment variable(s): {names}")


def load_deft_contract() -> DeftContract:
    """Return the default Deft contract used by this repository."""
    return DeftContract()

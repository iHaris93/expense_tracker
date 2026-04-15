"""Tests for the initial Deft runtime contract scaffold."""

from __future__ import annotations

import pytest

from deft import DeftContract, RuntimeEnvironment, load_deft_contract


def test_deft_contract_reports_missing_values() -> None:
    """Missing env vars should be returned in declaration order."""
    contract = DeftContract()
    env = {"GEMINI_API_KEY": "x"}
    assert contract.missing_env_vars(env=env) == (
        "GOOGLE_SHEETS_CREDENTIALS",
        "GOOGLE_SHEET_ID",
    )


def test_deft_contract_validate_raises_for_missing_values() -> None:
    """Validate should raise when required variables are missing."""
    contract = DeftContract()
    with pytest.raises(ValueError):
        contract.validate(env={})


def test_deft_contract_validate_passes_when_complete() -> None:
    """Validate should pass with a complete environment map."""
    contract = DeftContract()
    env = {
        "GEMINI_API_KEY": "x",
        "GOOGLE_SHEETS_CREDENTIALS": "credentials.json",
        "GOOGLE_SHEET_ID": "sheet-id",
    }
    contract.validate(env=env)


def test_default_contract_loader_uses_local_environment() -> None:
    """The scaffold should default to local environment operations."""
    contract = load_deft_contract()
    assert contract.default_environment == RuntimeEnvironment.LOCAL

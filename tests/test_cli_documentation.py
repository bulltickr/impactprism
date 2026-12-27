from pathlib import Path


def test_readme_documents_remediation_command_and_safe_default():
    readme = (Path(__file__).parents[1] / "README.md").read_text(encoding="utf-8")

    assert "impactprism remediate <repo_dir>" in readme
    assert "[FINDING_JSON | --finding PATH]" in readme
    assert "`--dry-run` (default)" in readme
    assert "`--apply`" in readme
    assert "produces a proposed plan without changing the repository by default" in readme


def test_readme_documents_exit_codes_for_all_cli_subcommands():
    readme = (Path(__file__).parents[1] / "README.md").read_text(encoding="utf-8")

    assert "| `doctor` | Repository/runtime checks pass |" in readme
    assert "| `diff` | No new findings in the comparison |" in readme
    assert "| `remediate` | Plan or apply completed successfully |" in readme

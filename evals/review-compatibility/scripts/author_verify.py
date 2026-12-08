"""Author checks for dev fixtures and golden evidence; not a skill benchmark."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    base = Path(__file__).resolve().parents[1]
    output = args.output.resolve()
    if output.is_relative_to(base / "inputs"):
        parser.error("verification output must be outside inputs")
    output.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((base / "dev-manifest.json").read_text(encoding="utf-8"))
    commands = []
    results = []

    def run(ident, name, argv, extra_env=None):
        env = os.environ.copy()
        env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
        if extra_env:
            env.update(extra_env)
        result = subprocess.run(
            argv, cwd=output, env=env, capture_output=True,
            text=True, encoding="utf-8", check=False,
        )
        case_output = output / ident
        case_output.mkdir(exist_ok=True)
        (case_output / f"{name}.stdout.txt").write_text(result.stdout, encoding="utf-8")
        (case_output / f"{name}.stderr.txt").write_text(result.stderr, encoding="utf-8")
        commands.append(dict(
            case=ident, name=name, argv=argv, cwd=str(output),
            environment=extra_env or {}, returncode=result.returncode,
        ))
        return result

    for case in manifest["cases"]:
        ident = case["id"]
        inputs = base / case["inputs"]
        expected = json.loads((base / case["expected"]).read_text(encoding="utf-8"))
        if ident == "D01":
            site = output / ident / "probe-site"
            (site / "templates").mkdir(parents=True, exist_ok=True)
            (site / "naru.yml").write_text(
                "site_name: Existing site\nsite_origin: https://example.com\n",
                encoding="utf-8",
            )
            template = site / "templates" / "template_search.html"
            template.write_text("{% if %}", encoding="utf-8")
            initial = template.read_bytes()
            for version, code in (("before", 0), ("after", 2)):
                environment = {
                    "PYTHONPATH": str(inputs / version / "src"),
                    "PYTHONUSERBASE": str(inputs / "support" / "env"),
                }
                imported = run(ident, f"{version}-import", [
                    sys.executable, "-c", "import naru; print(naru.__file__)",
                ], environment)
                assert imported.returncode == 0
                assert str(inputs / version / "src") in imported.stdout
                result = run(ident, version, [
                    sys.executable, "-m", "naru", "build", "--site-root", str(site),
                    "--output", str(output / ident / f"{version}-site"),
                ], environment)
                assert result.returncode == code, (ident, version, result.stderr)
                if version == "after":
                    assert "template_search.html" in result.stderr
            assert template.read_bytes() == initial
        else:
            for index, probe in enumerate(expected["probes"]):
                for version in ("before", "after"):
                    wanted = probe.get(version)
                    if wanted is None:
                        assert not (inputs / version / "program.py").exists()
                        continue
                    result = run(ident, f"{index}-{version}", [
                        sys.executable, str(inputs / version / "program.py"),
                        str(inputs / "originals" / probe["sample"]),
                    ])
                    assert result.returncode == wanted, (ident, version, result.stderr)
                    if f"{version}_stdout" in probe:
                        assert result.stdout.strip() == probe[f"{version}_stdout"]
                    if f"{version}_error" in probe:
                        assert probe[f"{version}_error"] in result.stderr
        results.append(dict(
            case=ident, author_verified=True, expected_label=expected["label"],
        ))

    original = json.loads((base / "dev-input-hashes.json").read_text(encoding="utf-8"))
    actual = {
        str(path.relative_to(base)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (base / "inputs/dev").rglob("*") if path.is_file()
    }
    assert original == actual, "Inputs changed during author verification"
    (output / "commands.json").write_text(
        json.dumps(commands, ensure_ascii=False, indent=2), encoding="utf-8",
    )
    summary = dict(
        author_verified_cases=len(results), all_passed=True,
        inputs_unchanged=True, skill_evaluation_executed=False, cases=results,
    )
    (output / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8",
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

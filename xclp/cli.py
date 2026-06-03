import argparse
import json
from pathlib import Path
import sys

from .audit import simple_static_audit, estimate_scores_from_audit
from .config import load_config
from .report import render_markdown_report
from .scoring import score_from_config


def configure_stdio() -> None:
    """Prefer UTF-8 output so symbols render correctly on Windows and CI."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8")


def write_or_print(text: str, output: str | None) -> None:
    if output:
        Path(output).write_text(text, encoding="utf-8")
        print(f"Written: {output}")
    else:
        print(text)


def cmd_report(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    result = score_from_config(config)
    report = render_markdown_report(result, config)
    write_or_print(report, args.output)
    return 0


def cmd_gate(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    result = score_from_config(config)
    min_score = float(args.min_score)
    payload = {
        "project": result.project_name,
        "L_code": result.L_code,
        "level": result.level,
        "gate": result.gate,
        "min_score": min_score,
        "passed": result.L_code >= min_score,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if result.L_code >= min_score else 1


def cmd_audit(args: argparse.Namespace) -> int:
    audit = simple_static_audit(args.path)
    estimated_scores = estimate_scores_from_audit(audit)
    config = {
        "project_name": Path(args.path).resolve().name,
        "scores": estimated_scores,
        "notes": [
            f"Source files: {audit['source_file_count']}",
            f"Total source lines: {audit['total_source_lines']}",
            f"Long files over 300 lines: {len(audit['long_files_over_300_lines'])}",
            f"Very long files over 800 lines: {len(audit['very_long_files_over_800_lines'])}",
        ],
        "recommendations": [
            "Use this audit as a rough first signal only.",
            "For serious adoption, combine static audit with human/AI architecture review.",
        ],
    }
    result = score_from_config(config)
    report = render_markdown_report(result, config)
    write_or_print(report, args.output)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="X-CLP: XuanZhen Code Life Protocol CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_report = sub.add_parser("report", help="Generate a Markdown code life report from config")
    p_report.add_argument("config", help="Path to YAML/JSON config")
    p_report.add_argument("--output", "-o", help="Output Markdown file")
    p_report.set_defaults(func=cmd_report)

    p_gate = sub.add_parser("gate", help="Run a score gate check")
    p_gate.add_argument("config", help="Path to YAML/JSON config")
    p_gate.add_argument("--min-score", default=60, help="Minimum L_code score")
    p_gate.set_defaults(func=cmd_gate)

    p_audit = sub.add_parser("audit", help="Run a lightweight static audit")
    p_audit.add_argument("path", nargs="?", default=".", help="Project path")
    p_audit.add_argument("--output", "-o", help="Output Markdown report")
    p_audit.set_defaults(func=cmd_audit)

    return parser


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except Exception as exc:
        print(f"xclp error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

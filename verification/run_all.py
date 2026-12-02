"""Run the repository's scientific reproduction checks."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def run_check(relative: str) -> str:
    result = subprocess.run(
        [sys.executable, str(ROOT / relative)],
        cwd=ROOT, capture_output=True, text=True,
    )
    if result.returncode:
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        raise SystemExit(result.returncode)
    print(f"PASS: {relative}")
    return result.stdout


def main() -> None:
    for relative in ("experiments/verify_readout.py", "experiments/check_schur.py", "verification/verify_haar_pair.py"):
        run_check(relative)
    copy_width = json.loads(run_check("verification/verify_copy_width.py"))
    streaming = json.loads(run_check("verification/verify_streaming_readout.py"))
    multiple_weak = json.loads(run_check("verification/verify_multiple_weak_levels.py"))
    sharp_rank_two = json.loads(run_check("verification/verify_sharp_rank_two.py"))
    readout = json.loads((ROOT / "experiments/results/readout.json").read_text())
    schur = json.loads((ROOT / "experiments/results/schur.json").read_text())
    haar = json.loads((ROOT / "experiments/results/haar_pair.json").read_text())
    print(json.dumps({
        "haar_status": haar["status"],
        "haar_integral_cases": len(haar["cases"]),
        "sharp_rank_two": sharp_rank_two,
        "readout_status": readout["status"],
        "tensor_checks": readout["tensor_checks"],
        "finite_design_moments": readout["finite_design_moments"],
        "finite_pair_fi": readout["finite_pair_fi"],
        "exact_schur_cases": schur["schur_case_count"],
        "exact_character_projector_cases": schur["projector_case_count"],
        "schur_all_passed": schur["all_passed"],
        "copy_width_status": copy_width["status"],
        "copy_width_exact_word_cases": copy_width["exact_word_cases"],
        "copy_width_weak_qubit_cases": copy_width["weak_qubit_cases"],
        "copy_width_exact_flag_cases": copy_width["exact_flag_cases"],
        "copy_width_crossover_examples": len(copy_width["crossover_examples"]),
        "streaming_status": streaming["status"],
        "streaming_exact_transcripts": streaming["exact_transcript_cases"],
        "streaming_full_fisher_cases": streaming["full_fisher_cases"],
        "streaming_crossover_examples": len(streaming["crossover_examples"]),
        "multiple_weak_status": multiple_weak["status"],
        "multiple_weak_exact_word_cases": multiple_weak["exact_word_cases"],
        "multiple_weak_crossover_examples": len(multiple_weak["crossover_examples"]),
        "multiple_weak_endpoint_examples": multiple_weak["endpoint_examples"],
    }, indent=2))


if __name__ == "__main__":
    main()

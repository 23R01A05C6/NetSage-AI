import json
from pathlib import Path
import pandas as pd


# --------------------------------------------------
# Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_ROOT / "data" / "cases.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
PROMPT_FILE = PROJECT_ROOT / "prompts" / "diagnose_prompt.md"

OUTPUT_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# Load prompt
# --------------------------------------------------

def load_prompt():
    if not PROMPT_FILE.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {PROMPT_FILE}"
        )

    return PROMPT_FILE.read_text(encoding="utf-8")


# --------------------------------------------------
# Build an AI-ready case prompt
# --------------------------------------------------

def build_case_prompt(case, system_prompt):

    return f"""
{system_prompt}

---

Analyze the following network troubleshooting case.

Case ID:
{case["case_id"]}

Issue Type:
{case["issue_type"]}

Symptom:
{case["symptom"]}

Topology Notes:
{case["topology_notes"]}

Command Output:
{case["command_output"]}

Known Network Context:
The case is from a Cisco-style networking laboratory.

Return ONLY the JSON structure requested by the system prompt.
"""


# --------------------------------------------------
# Main program
# --------------------------------------------------

def main():

    print("=" * 60)
    print("NetSage AI - AI Diagnosis Preparation")
    print("=" * 60)

    if not DATA_FILE.exists():
        print(f"ERROR: Dataset not found: {DATA_FILE}")
        return

    cases = pd.read_csv(DATA_FILE)

    system_prompt = load_prompt()

    prompt_output_dir = OUTPUT_DIR / "ai_prompts"
    prompt_output_dir.mkdir(exist_ok=True)

    prompt_records = []

    for _, case in cases.iterrows():

        case_prompt = build_case_prompt(
            case,
            system_prompt
        )

        case_id = case["case_id"]

        output_file = prompt_output_dir / f"{case_id}.txt"

        output_file.write_text(
            case_prompt,
            encoding="utf-8"
        )

        prompt_records.append({
            "case_id": case_id,
            "prompt_file": str(output_file.relative_to(PROJECT_ROOT))
        })

        print(f"Prepared AI prompt: {case_id}")

    index_file = OUTPUT_DIR / "ai_prompt_index.csv"

    pd.DataFrame(prompt_records).to_csv(
        index_file,
        index=False
    )

    print("\n" + "=" * 60)
    print("AI diagnosis prompts prepared successfully.")
    print(f"Prompt files: {prompt_output_dir}")
    print(f"Index file: {index_file}")
    print("=" * 60)


if __name__ == "__main__":
    main()
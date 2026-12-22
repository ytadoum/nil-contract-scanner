# analyzer.py
import re
from pathlib import Path
from rules import RED_FLAG_RULES


def analyze_contract(file_path: str) -> None:
    text = Path(file_path).read_text(encoding="utf-8")
    # Split contract into rough sentences for context
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    findings = []
    for i, sentence in enumerate(sentences, start=1):
        for flag_name, rule in RED_FLAG_RULES.items():
            if re.search(rule["pattern"], sentence, flags=re.IGNORECASE):
                findings.append({
                    "sentence_num": i,
                    "flag": flag_name,
                    "severity": rule["severity"],
                    "reason": rule["reason"],
                    "excerpt": " ".join(sentence.split())
                })

    print(f"=== NIL Contract Risk Report: {file_path} ===")
    if not findings:
        print("No automated red flags detected. Human legal review is still required.")
        return

    print(f"Found {len(findings)} potential issue(s):\n")
    for item in findings:
        print(f"[{item['severity']}] {item['flag']} (Sentence {item['sentence_num']})")
        print(f"  Excerpt: \"{item['excerpt']}\"")
        print(f"  Why it matters: {item['reason']}\n")

    print("Disclaimer: This tool performs automated pattern matching for educational")
    print("purposes only and does not constitute legal advice.")


if __name__ == "__main__":
    analyze_contract("sample_contract.txt")

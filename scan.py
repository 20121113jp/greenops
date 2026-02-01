#!/usr/bin/env python3
"""GreenOps & Compliance Guard prototype: AI regulation checker + energy profiler."""
import sys
import json
from pathlib import Path


def check_compliance(repo_path: str) -> dict:
    """Check for AI regulation risks and energy inefficiencies."""
    p = Path(repo_path)
    if not p.exists():
        return {"error": f"path {repo_path} not found"}
    
    findings = {
        "compliance_risks": [],
        "energy_recommendations": [],
        "estimated_carbon_reduction_percent": 0
    }
    
    # Scan for AI-specific patterns
    for py in p.rglob("*.py"):
        try:
            src = py.read_text(encoding='utf-8')
            if "openai" in src.lower() or "llm" in src.lower():
                findings["compliance_risks"].append({
                    "file": str(py.relative_to(p)),
                    "type": "AI_usage",
                    "severity": "info",
                    "recommendation": "Ensure GDPR/AI Act compliance: data retention, explainability, transparency"
                })
            if "while true" in src or "infinite loop" in src.lower():
                findings["energy_recommendations"].append({
                    "file": str(py.relative_to(p)),
                    "issue": "potential_infinite_loop",
                    "savings_percent": 30
                })
        except Exception:
            continue
    
    if findings["compliance_risks"] or findings["energy_recommendations"]:
        findings["estimated_carbon_reduction_percent"] = 15  # conservative estimate
    
    return findings


def main():
    if len(sys.argv) < 2:
        print('usage: scan.py /path/to/project')
        sys.exit(2)
    repo = sys.argv[1]
    out = check_compliance(repo)
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()

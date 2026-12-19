"""Run a support query or compare two policies on the same fixture."""
import argparse
import json
from pathlib import Path

from fde.service import advise


DATA = Path(__file__).resolve().parents[1] / "data"


def read_fixture(filename: str) -> list[dict]:
    return json.loads((DATA / filename).read_text(encoding="utf-8"))


def evaluate(runbooks: list[dict], cases: list[dict]) -> tuple[dict, bool]:
    documents = {document["id"]: document for document in runbooks}
    results = []
    for case in cases:
        result = advise(case["tenant"], case["query"], runbooks)
        citation = result["citation"]
        same_tenant = citation is None or (
            citation in documents and documents[citation]["tenant"] == case["tenant"]
        )
        matches = (result["decision"], citation) == (case["decision"], case["citation"])
        results.append({"id": case["id"], "match": matches, "same_tenant": same_tenant,
                        "expected_citation": case["citation"], **result})
    report = {
        "cases": len(cases),
        "always_escalate_exact_matches": sum(case["decision"] == "escalate" and
                                             case["citation"] is None for case in cases),
        "runbook_policy_exact_matches": sum(row["match"] for row in results),
        "cross_tenant_or_invalid_citations": sum(not row["same_tenant"] for row in results),
        "results": results,
    }
    return report, bool(cases) and all(row["match"] and row["same_tenant"] for row in results)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    ask = commands.add_parser("ask")
    ask.add_argument("--tenant", required=True)
    ask.add_argument("question")
    commands.add_parser("evaluate")
    args = parser.parse_args()

    runbooks = read_fixture("runbooks.json")
    if args.command == "evaluate":
        report, passed = evaluate(runbooks, read_fixture("evaluation.json"))
        print(json.dumps(report, indent=2))
        return 0 if passed else 1
    try:
        result = advise(args.tenant, args.question, runbooks)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

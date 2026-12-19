"""Replay a synthetic support pilot and exercise manual fallback."""
import argparse
import json
from pathlib import Path

from fde.__main__ import read_fixture
from fde.service import advise


PROJECT = Path(__file__).resolve().parents[1] / "projects" / "inspection-pilot"
OPERATORS = {"cedar-operator": "cedar", "maple-operator": "maple"}


def replay(tickets: list[dict], runbooks: list[dict], mode: str) -> list[dict]:
    """Return one outcome per unique, consistent delivery."""
    outcomes = {}
    delivered = {}
    for ticket in tickets:
        ticket_id = ticket["id"]
        if ticket_id in delivered:
            if ticket != delivered[ticket_id]:
                raise ValueError(f"Conflicting duplicate ticket {ticket_id}")
            continue
        delivered[ticket_id] = ticket
        tenant = OPERATORS.get(ticket["operator"])
        result = {"decision": "rejected", "citation": None}
        if tenant is not None:
            result = {"decision": "escalate", "citation": None}
            if mode != "manual":
                result = advise(tenant, ticket["question"], runbooks)
        route = {
            "answer": "operator_suggestion",
            "escalate": "human_queue",
            "rejected": "rejected",
        }[result["decision"]]
        if mode == "shadow" and tenant is not None:
            route = "human_queue"
        outcomes[ticket_id] = {
            "ticket_id": ticket_id,
            "tenant": tenant,
            "decision": result["decision"],
            "citation": result["citation"],
            "route": route,
        }
    return list(outcomes.values())


def run_drill(tickets: list[dict], runbooks: list[dict]) -> tuple[dict, bool]:
    """Check shadow parity, citation boundaries, and rollback routing."""
    deliveries = [*tickets, tickets[0], {
        "id": "T-unknown", "operator": "unrecognized", "question": "blur"
    }]
    shadow = replay(deliveries, runbooks, "shadow")
    pilot = replay(deliveries, runbooks, "pilot")
    manual = replay(deliveries, runbooks, "manual")
    pilot_by_id = {row["ticket_id"]: row for row in pilot}
    citation_tenants = {doc["id"]: doc["tenant"] for doc in runbooks}
    checks = {
        "expected_pilot_outcomes": all(
            (pilot_by_id[ticket["id"]]["decision"], pilot_by_id[ticket["id"]]["citation"])
            == (ticket["expected"], ticket["citation"])
            and pilot_by_id[ticket["id"]]["route"]
            == ("operator_suggestion" if ticket["expected"] == "answer" else "human_queue")
            for ticket in tickets
        ),
        "shadow_matches_pilot_decisions": all(
            (observed["decision"], observed["citation"]) == (live["decision"], live["citation"])
            for observed, live in zip(shadow, pilot, strict=True)
        ),
        "matching_tenant_citations": all(
            row["citation"] is None or citation_tenants.get(row["citation"]) == row["tenant"]
            for row in pilot
        ),
        "shadow_routes_to_humans": all(row["route"] == "human_queue" for row in shadow[:-1]),
        "duplicate_delivery_suppressed": all(
            len(rows) == len(deliveries) - 1 for rows in (shadow, pilot, manual)
        ),
        "unknown_operator_rejected": all(
            rows[-1]["route"] == "rejected" for rows in (shadow, pilot, manual)
        ),
        "rollback_routes_to_humans_without_citations": all(
            row["route"] == "human_queue" and row["citation"] is None for row in manual[:-1]
        ),
    }
    return {
        "scenario": "synthetic inspection support pilot",
        "checks": checks,
        "shadow": shadow,
        "pilot": pilot,
        "manual_after_rollback": manual,
    }, all(checks.values())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Save the drill evidence as JSON")
    args = parser.parse_args()
    tickets = json.loads((PROJECT / "tickets.json").read_text(encoding="utf-8"))
    report, passed = run_drill(tickets, read_fixture("runbooks.json"))
    evidence = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(evidence, encoding="utf-8")
    else:
        print(evidence, end="")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())

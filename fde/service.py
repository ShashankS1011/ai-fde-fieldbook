"""Deterministic runbook retrieval with citation and abstention."""
import re


def advise(tenant: str, question: str, runbooks: list[dict]) -> dict:
    eligible = [document for document in runbooks if document["tenant"] == tenant]
    if not eligible:
        raise ValueError("Unknown tenant")
    tokens = set(re.findall(r"[a-z]+", question.lower()))
    ranked = sorted(
        ((len(tokens.intersection(document["terms"])), document) for document in eligible),
        key=lambda candidate: candidate[0],
        reverse=True,
    )
    score, best = ranked[0]
    tied = len(ranked) > 1 and ranked[1][0] == score
    if score == 0 or tied:
        return {"decision": "escalate", "citation": None,
                "guidance": "Ask a human reviewer to identify the applicable runbook."}
    return {"decision": "answer", "citation": best["id"], "guidance": best["guidance"]}

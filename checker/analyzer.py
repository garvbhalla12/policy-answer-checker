"""Explainable, conservative text matching for policy claims."""
from .models import SUPPORTED, NOT_SUPPORTED, PARTIALLY_SUPPORTED
from .text_utils import claims, negative, sentences, tokens


def _compare(claim: str, reference: list[str]) -> dict:
    words = tokens(claim)
    best = None
    best_score = 0.0
    for sentence in reference:
        evidence_words = tokens(sentence)
        score = len(words & evidence_words) / max(len(words), 1)
        if score > best_score:
            best, best_score = sentence, score
    if not best:
        verdict, reason = NOT_SUPPORTED, "No meaningful matching policy language was found."
    else:
        evidence_words = tokens(best)
        numbers = {w for w in words if w.isdigit()}
        policy_numbers = {w for w in evidence_words if w.isdigit()}
        if negative(words) != negative(evidence_words):
            verdict, reason = NOT_SUPPORTED, "The claim and policy have different negation."
        elif numbers and not numbers <= policy_numbers:
            verdict, reason = NOT_SUPPORTED, "The claim specifies a number absent from the matching policy sentence."
        elif words <= evidence_words:
            verdict, reason = SUPPORTED, "The matching policy sentence contains the claim's content words."
        elif best_score >= 0.5 and len(words & evidence_words) >= 2:
            verdict, reason = PARTIALLY_SUPPORTED, "Some content matches, but additional details lack a match."
        else:
            verdict, reason = NOT_SUPPORTED, "The overlap is too limited to establish support."
    return {"claim": claim, "verdict": verdict, "explanation": reason, "evidence": best}


def check_answer(reference_text: str, answer_text: str) -> dict:
    """Check each answer claim and return results with verdict counts."""
    reference = sentences(reference_text)
    results = [_compare(claim, reference) for claim in claims(answer_text)]
    summary = {v: sum(r["verdict"] == v for r in results)
               for v in (SUPPORTED, NOT_SUPPORTED, PARTIALLY_SUPPORTED)}
    verdicts = {r["verdict"] for r in results}
    if not verdicts or verdicts == {NOT_SUPPORTED}:
        overall = NOT_SUPPORTED
    elif verdicts == {SUPPORTED}:
        overall = SUPPORTED
    else:
        overall = PARTIALLY_SUPPORTED
    return {"claims": results, "summary": summary, "overall_verdict": overall}

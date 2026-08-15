from backend.intelligence.evidence_schema import Evidence
from backend.intelligence.account_intelligence import (
    AccountIntelligence,
)


def reason_about_account(
    account_id: str,
    evidence: list[Evidence],
) -> AccountIntelligence:

    high_risks = [
        e
        for e in evidence
        if e.signal == "negative"
        and e.severity == "high"
    ]

    negative_evidence = [
        e
        for e in evidence
        if e.signal == "negative"
    ]

    positive_evidence = [
        e
        for e in evidence
        if e.signal == "positive"
    ]

    risks = [
        e.claim
        for e in negative_evidence
    ]

    opportunities = [
        e.claim
        for e in evidence
        if e.evidence_type == "opportunity"
    ]

    stakeholders = [
        e.claim
        for e in evidence
        if e.evidence_type == "stakeholder"
    ]

    if high_risks:
        health = "At Risk"
        health_reason = (
            high_risks[0].claim
        )

    elif negative_evidence:
        health = "Watch"
        health_reason = (
            negative_evidence[0].claim
        )

    else:
        health = "Healthy"
        health_reason = (
            positive_evidence[0].claim
            if positive_evidence
            else "No significant negative signals detected."
        )

    next_actions = []

    if high_risks:
        next_actions.append(
            "Address the highest-severity customer risk."
        )

    if opportunities:
        next_actions.append(
            "Follow up on identified expansion or opportunity signals."
        )

    if not next_actions:
        next_actions.append(
            "Continue regular customer engagement."
        )

    return AccountIntelligence(
        account_id=account_id,
        health=health,
        health_reason=health_reason,
        renewal_status=(
            "Attention required"
            if high_risks
            else "No immediate risk detected"
        ),
        top_risks=risks[:5],
        opportunities=opportunities[:5],
        next_actions=next_actions[:5],
        stakeholder_summary=(
            "; ".join(stakeholders[:3])
        ),
    )
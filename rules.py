# rules.py
# Dictionary of regex patterns representing common NIL contract red flags.

RED_FLAG_RULES = {
    "Perpetual Image Rights": {
        "pattern": r"\b(in perpetuity|perpetual license|forever|lifetime rights)\b",
        "severity": "HIGH",
        "reason": "Grants the brand lifetime rights to the athlete's Name, Image, and Likeness for a one-time fee instead of a fixed term (typically 1-2 years)."
    },
    "Broad Exclusivity": {
        "pattern": r"\b(exclusive|exclusively)\b.*?\b(all athletic|all beverages|all apparel|any competing|entire category)\b",
        "severity": "HIGH",
        "reason": "Overly broad category exclusivity can block the athlete from signing larger deals with other brands during the contract term."
    },
    "Blocks School/Compliance Disclosure": {
        "pattern": r"\b(strictly confidential|shall not disclose|prohibited from disclosing)\b",
        "severity": "HIGH",
        "reason": "Confidentiality clauses that do not carve out exceptions for the athlete's school, conference, or compliance reporting can put eligibility at risk."
    },
    "Pay-for-Play / Athletic Performance": {
        "pattern": r"\b(playing time|starter status|touchdowns|points scored|winning)\b",
        "severity": "HIGH",
        "reason": "Compensation tied to athletic performance or playing time resembles 'pay-for-play' rather than legitimate NIL services."
    },
    "Extended Payment Window": {
        "pattern": r"\b(net[- ]?90|net[- ]?120|90 days|120 days)\b",
        "severity": "MEDIUM",
        "reason": "Payment timelines of 90+ days are unfavorable without an upfront deposit; standard terms are typically within 30 days of deliverable completion."
    }
}

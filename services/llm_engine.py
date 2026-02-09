from schemas.c01_own_funds_schema import CorepOutput

def llm_generate_structured_output(scenario: dict, rules: str) -> CorepOutput:
    return CorepOutput(
        entries=[
            {
                "template": "C01.00",
                "row": "010",
                "column": "010",
                "description": "Common Equity Tier 1 instruments",
                "value_gbp": scenario["amount"],
                "justification": {
                    "rule_source": "PRA Rulebook Own Funds Article 26",
                    "rule_excerpt": "CET1 instruments shall be recognised as own funds"
                }
            }
        ],
        assumptions=[
            "Instrument meets CET1 eligibility criteria",
            "Instrument is fully paid-in"
        ]
    )

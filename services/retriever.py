def retrieve_rules(query: str) -> str:
    with open("rules/own_funds_rules.txt") as f:
        return f.read()

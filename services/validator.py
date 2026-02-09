def validate(output):
    issues = []
    for entry in output.entries:
        if entry.value_gbp <= 0:
            issues.append("Capital amount must be positive")
    return issues

def render_template(output):
    table = []
    for e in output.entries:
        table.append({
            "Template": e.template,
            "Row": e.row,
            "Column": e.column,
            "Description": e.description,
            "Amount (GBP)": e.value_gbp
        })
    return table

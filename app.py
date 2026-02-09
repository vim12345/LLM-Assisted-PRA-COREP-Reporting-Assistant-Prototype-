from fastapi import FastAPI
import json

from services.retriever import retrieve_rules
from services.llm_engine import llm_generate_structured_output
from services.renderer import render_template
from services.validator import validate

app = FastAPI()

@app.post("/corep/assist")
def assist():
    with open("demo_input.json") as f:
        scenario = json.load(f)

    rules = retrieve_rules(scenario["question"])
    structured_output = llm_generate_structured_output(scenario, rules)
    validation_issues = validate(structured_output)
    rendered = render_template(structured_output)

    return {
        "corep_output": structured_output.dict(),
        "rendered_template": rendered,
        "validation_issues": validation_issues
    }

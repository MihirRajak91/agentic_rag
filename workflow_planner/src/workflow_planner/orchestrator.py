import logging
from workflow_planner.prompt_builder import build_prompt
from workflow_planner.llm.openai_client import OpenAIPlannerLLM
from workflow_planner.extraction.markdown_parser import extract_codes

logger = logging.getLogger(__name__)
llm = OpenAIPlannerLLM(model="gpt-4o-mini")

def plan_workflow(user_input: str):
    prompt = build_prompt(user_input)         # core + retrieved rules + catalog slices
    workflow_plan = llm.generate(prompt)      # markdown text
    codes_output = extract_codes(workflow_plan)
    return workflow_plan, codes_output

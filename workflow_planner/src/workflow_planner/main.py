"""CLI + FastAPI entrypoint for workflow planner."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel
from rich import print
from dotenv import load_dotenv

from workflow_planner.orchestrator import plan_workflow


app = FastAPI(title="Workflow Planner")


class PlanRequest(BaseModel):
    request: str


class PlanResponse(BaseModel):
    output: str


@app.post("/plan", response_model=PlanResponse)
def plan_endpoint(payload: PlanRequest) -> PlanResponse:
    """Plan a workflow via API."""
    return PlanResponse(output=plan_workflow(payload.request))


def cli() -> None:
    """Run a simple REPL-style planner."""
    load_dotenv()
    print("[bold]Workflow Planner[/bold]")
    print("Enter a request (empty line to exit).")
    while True:
        user_input = input("> ").strip()
        if not user_input:
            break
        result = plan_workflow(user_input)
        print(result)


if __name__ == "__main__":
    cli()

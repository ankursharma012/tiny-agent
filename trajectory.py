
from response import Response
from step import Step

class Trajectory:
    """Record agent execution as a sequence of runs"""

    def __init__(self) -> None:
        self.runs: list[dict] = []

    def initialise(self, query: str) -> None:
        """Register a new run with the given query"""
        self.runs.append({"query" : query, "steps" : []})

    def add(self, response: Response, observation: str | None = None) -> None :
        """Record a step from a response, optionally with an observation"""

        #Add THOUGHT
        step = Step(
            thought=response.reasoning or "",
            metadata=response.metadata
        )

        if observation is not None:
            step.action = response.tool_call
            step.observation = observation
        else:
            step.answer = response.content

        self.runs[-1]["steps"].append(step)
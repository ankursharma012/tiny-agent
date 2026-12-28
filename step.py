from dataclasses import dataclass

@dataclass
class Step:
    """A single step in an agent's trajectory"""
    thought: str= ""     # Model's reasoning
    action: dict | None = None # Tool execution that harness will execute
    observation: str | None = None # Output from the tool
    answer: str | None = None # Final answer that is populated on the terminal step when agent stops calling tool
    metadata: dict | None = None # Per step telemetry


class TinyAgent:
    """A minimal, modular and educational agent framework"""

    def __init__(self):
        self.llm = None #Chapter 2 and 3 will add LLM
        self.memory = None # Chapter 4 will add memory
        self.tools = None # CHapter 5 will add tools
        self.planner = None # Chapter 06 will add planning

    
    def run(self, task: str) -> str:
        """Run the agent on a task"""
        print(self._step(task=task))

    def _step(self, task: str) -> str:
        """Perform a single step"""
        return f"Received: {task}"

    def _execute_action(self, action: str) -> str:
        """Execute a tool action"""
        # Placeholder that will be implemented in later chapters
        return f"Executed action: {action}"    

agent = TinyAgent()
agent.run("what is 2 + 2 ?")
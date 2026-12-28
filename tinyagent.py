from llm import LLM
from trajectory import Trajectory
from response import Response

class TinyAgent:
    """A minimal, modular and educational agent framework"""

    def __init__(self, llm: LLM):
        self.llm = llm 
        self.memory = None # Chapter 4 will add memory
        self.tools = None # CHapter 5 will add tools
        self.planner = None # Chapter 06 will add planning

        self.trajectory = Trajectory()

    
    def run(self, task: str) -> str:
        """Run the agent on a task"""
        self.trajectory.initialise(task)
        return self._step(task=task)

    def _step(self, task: str) -> str:
        """Perform a single step"""
        messages = [{"role" : "user", "content" : task}]
        response: Response = self.llm.generate(messages=messages)
        self.trajectory.add(response)
        return response.content

    def _execute_action(self, action: str) -> str:
        """Execute a tool action"""
        # Placeholder that will be implemented in later chapters
        return f"Executed action: {action}"    

# Re-initialize the LLM with the updated class
# api_key = os.environ['GEMINI_API_KEY']
llm = LLM(model="google/gemma-4-31b-it", api_key='OPENROUTER_API_KEY', 
          base_url="https://openrouter.ai/api/v1")
agent = TinyAgent(llm=llm)
response = agent.run("What is 2 + 2 ?")
print(response)
 
# Generate a `Response` dataclass
# response = llm.generate([{"role": "user", "content": "Hi! How's life?"}])
# print(response)
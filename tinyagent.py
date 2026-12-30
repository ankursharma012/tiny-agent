from llm import LLM
from trajectory import Trajectory
from response import Response
from memory import Memory
from trimmingmemory import TrimmingMemory
from summarizationmemory import SummarizationMemory

class TinyAgent:
    """A minimal, modular and educational agent framework"""

    def __init__(self, llm: LLM, memory: Memory):
        self.llm = llm 
        self.memory = memory
        self.tools = None # CHapter 5 will add tools
        self.planner = None # Chapter 06 will add planning

        self.trajectory = Trajectory()

    
    def run(self, task: str) -> str:
        """Run the agent on a task"""
        self.memory.add("user", content=task)
        self.trajectory.initialise(task)
        return self._step(task=task)

    def _step(self, task: str) -> str:
        """Perform a single step"""
        response: Response = self.llm.generate(self.memory.get_messages())
        self.memory.add(role="assistant", content=response.content)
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

# # Use Case1: Add memory to the agent
# memory = Memory()
# agent_with_memory = TinyAgent(llm=llm, memory=memory)

# # First query
# first_response = agent_with_memory.run("Hi! I am Ankur!")
# print(first_response)

# print(f"\n\n\n\***************")

# second_response = agent_with_memory.run("Do you know my name ?")
# print(second_response)

# # Use Case2: Add trimming memory to the agent
# memory = TrimmingMemory()
# agent = TinyAgent(llm, memory)

# # Run some interactions
# response_1 = agent.run("Hi! I'm reading 'An Illustrated Guide to AI Agents'.")
# response_2 = agent.run("There are many flamingos in this book, why?")
# response_3 = agent.run("What is 1+1?")
# response_4 = agent.run("What is 2+2?")

# # Inspect the memory as done before
# print(agent.memory.get_messages())

# Use Case3: Add trimming memory to the agent
memorysum = SummarizationMemory(llm)
agentSum = TinyAgent(llm, memory=memorysum)
# Run a query
response = agentSum.run("Hi, my name is Sarah. Why are flamingos pink?")
print(agentSum.memory.get_messages())
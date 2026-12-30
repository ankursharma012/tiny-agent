from memory import Memory
from llm import LLM

class SummarizationMemory(Memory):
    """Memory that compresses past turns into a running memory"""

    def __init__(self, llm:LLM):
        super().__init__()
        self.llm = llm

    def add(self, role, content, tool_call = None, **kwargs):
        # Add the new message first using the parent class
        super().add(role, content, tool_call, **kwargs)

        #After each completed turn, update the running summary.
        # The completed tunr is indicated by role as "assistant"
        if role == "assistant":
            # Split existing summary from new conversation
            summary = ""
            conversation = ""
            for message in self.messages:
                if message["role"] == "system":
                    summary = message["content"]
                else:
                    conversation += f"{message['role']}: {message['content']}\n"

            # Ask LLM to extend the summary with the new conversation
            prompt = f"""Update the summary with the new conversation.
            
            Summary: {summary}

            Conversation: {conversation}
            Output the updated summary only"""
            response = self.llm.generate([{"role": "user", "content": prompt}])
            self.messages = [{"role": "system", "content": response.content}]
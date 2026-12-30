class Memory:

    def __init__(self):
        self.messages = []

    def add(self, role: str, content: str, tool_call: dict | None = None, **kwargs
            ) -> None:
        """Add a message to memory"""
        message = {"role": role, "content": content}

        if tool_call:
            message["tool_call"] = [tool_call]

        # Append messages to memory
        self.messages.append(message)

    def get_messages(self) -> list[dict]:
        """Get all messages"""
        return self.messages
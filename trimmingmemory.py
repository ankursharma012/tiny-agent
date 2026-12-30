from memory import Memory


class TrimmingMemory(Memory):
    """Memory that keep sonly the last two user/assistant turns"""

    def add(self, role: str, content: str, tool_call = None, **kwargs) -> None:
        #Add the new message first using the parent class (Memory)
        super().add(role, content, None, **kwargs)
        system = [
            message 
            for message in self.messages 
            if message["role"] == "system"
            ]

        turns = [
            message 
            for message in self.messages
            if message["role"] != "system"
        ]
        self.messages = system + turns[-4:]

    
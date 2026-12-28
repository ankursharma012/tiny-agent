import json
import urllib.request
import os
from response import Response

class LLM:

    def __init__(
            self, 
            model: str, 
            base_url:str= None, 
            api_key:str= "no_key", 
            think:bool = False
            ):
        """Initialise the LLM with the given model"""
        self.model = model
        self.base_url = base_url
        if api_key != "no_key":
            self.api_key = os.environ[api_key]
        else:
            self.api_key = api_key
        self.think = think

    def generate(
            self, messages: list[dict], tools: list | None = None
    ) -> Response:
        """Generate a response from the LLM given a list of messages """

        # Build the request body
        body = {
            "model": self.model,
            "messages": messages
        }

        #Tools and reasoning
        if tools:
            body["tools"] = tools
        if not self.think:
            body["reasoning_effort"] = "none"

        # Post to OpenAI-compatible /chat/completions endpoints
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(body).encode(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            },
        )

        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read())

        #Extract message, tool_call, and metadata
        message = data["choices"][0]["message"]
        tool_calls = message.get("tool_calls")
        tool_call = tool_calls[0] if tool_calls else None
        metadata = {
            "model": data["model"],
            "prompt_tokens": data["usage"]["prompt_tokens"],
            "completion_tokens": data["usage"]["completion_tokens"]
        }

        return Response(
            content= message.get("content"),
            reasoning=message.get("reasoning"),
            tool_call=tool_call,
            metadata=metadata
        )

        
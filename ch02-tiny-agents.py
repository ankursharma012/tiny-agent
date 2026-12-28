# import urllib.request
# import json
# import os

# # Prepare request

# # #Use below code snippet for local downloaded Ollama
# # #Ollama is a server that you can install locally and that hosts your LLM. However, it will also
# # #occupy lot of memory. So, prefer to use API
# # data = json.dumps(
# #     {
# #         "model":"qwen3.5:4b",
# #         "messages":[{"role": "user", "content": "Hi! How is life"}]
# #     }
# # ).encode("utf-8")

# # #Post request
# # req = urllib.request.Request(
# #     url="http://localhost:11434/v1/chat/completions",
# #     data=data,
# #     headers={"Content-Type": "application/json"}
# # )

# # Or via OpenRouter (cloud). Same request shape; the differences are the URL,
# # the model name OpenRouter hosts, and a Bearer token in the Authorization header:
# # data = json.dumps(
# #     {
# #         "model": "google/gemma-4-31b-it:free",
# #         "messages": [{"role": "user", "content": "Hi! How's life?"}]
# #     }
# # ).encode("utf-8")
# # req = urllib.request.Request(
# #     url="https://openrouter.ai/api/v1/chat/completions",
# #     data=data,
# #     headers={
# #         "Content-Type": "application/json",
# #         "Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
# #     },
# # )

# data = json.dumps(
#     {
#         "model": "gemma-4-31b-it",
#         "messages": [{"role": "user", "content": "Hi! How's life?"}],
#     }
# ).encode("utf-8")

# req = urllib.request.Request(
#     url="https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
#     data=data,
#     headers={
#         "Content-Type": "application/json",
#         "Authorization": f"Bearer {os.environ['GEMINI_API_KEY']}",
#     },
# )


# with urllib.request.urlopen(req) as response:
#     result = json.loads(response.read())

# print(result["choices"][0])

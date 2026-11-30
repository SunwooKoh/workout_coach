from parse import client, MODEL

response = client.messages.create(
    model=MODEL,
    max_tokens=200,
    messages=[{"role": "user", "content": "bench 3x10 60gk"}],
)

print(type(response))
print("=" * 10)
print(response)
print("=" * 10)
print(response.model_dump_json(indent=2))
print("=" * 10)
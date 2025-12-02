import openai

openai.api_key = "EMPTY"
openai.api_base = "http://192.168.2.12:22223/v1"

response = openai.ChatCompletion.create(
    model="/workspace/models/deepseek_32b",
    messages=[{"role": "user", "content": "Who are you?"}],
    max_tokens=512,
    temperature=0.7,
    top_p=0.8,
    presence_penalty=1.0,
    top_k=20,
)

print(response.choices[0].message["content"])
print('test_git')
# 更新了一版本注释
# 更新了一版本注释v2
from openai import OpenAI
import httpx

# SDK 方式调用：不直接传 enable_thinking；非标准字段通过 extra_body 传递
api_base = "http://211.136.33.221:22222/v1"
api_key = "EMPTY"  # 本地推理服务通常忽略

http_client = httpx.Client(
    timeout=120.0,
    headers={
        "User-Agent": "curl/8.0.0",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Connection": "close",
    },
    trust_env=False,            # 忽略系统代理
    follow_redirects=False,
    http2=False,
)

client = OpenAI(base_url=api_base, api_key=api_key, http_client=http_client)

try:
    resp = client.chat.completions.create(
        model="/workspace/models/qwen3_32b",
        messages=[
            {"role": "user", "content": "Give me a short introduction to large language models."}
        ],
        temperature=0.7,
        top_p=0.8,
        max_tokens=512,
        presence_penalty=1.0,
        # 非官方字段通过 extra_body 传递
        extra_body={
            "top_k": 20,
            "chat_template_kwargs": {"enable_thinking": False},
        },
    )
    content = resp.choices[0].message.content
    print("Chat response:", content)
except Exception as e:
    print("Request failed:", e)



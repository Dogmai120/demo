import requests

# 与 curl 完全一致的请求
url = "http://211.136.33.221:22222/v1/chat/completions"
headers = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "Connection": "close",
    "User-Agent": "curl/8.0.0",
}
payload = {
    "model": "/workspace/models/qwen3_32b",
    "messages": [
        {"role": "user", "content": "Give me a short introduction to large language models."}
    ],
    "temperature": 0.7,
    "top_p": 0.8,
    "max_tokens": 512,
    "presence_penalty": 1.0,
    "top_k": 20,
    "chat_template_kwargs": {"enable_thinking": False}
}

try:
    session = requests.Session()
    session.trust_env = False  # 忽略系统代理环境变量
    resp = session.post(
        url,
        headers=headers,
        json=payload,
        timeout=120,
        allow_redirects=False,
        proxies={"http": None, "https": None},
    )
    # 若非 2xx，直接输出服务端返回，便于诊断
    if not resp.ok:
        print("HTTP", resp.status_code, resp.text)
    else:
        data = resp.json()
        # 兼容常见 OpenAI 格式
        content = None
        try:
            content = data["choices"][0]["message"].get("content")
        except Exception:
            content = data
        print("Chat response:", content)
except Exception as exc:
    print("Request failed:", exc)




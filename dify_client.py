import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DIFY_API_KEY", "").strip()
BASE_URL = os.getenv("DIFY_BASE_URL", "https://api.dify.ai/v1").strip().rstrip("/")

if not API_KEY:
    raise SystemExit("缺少 DIFY_API_KEY，请检查 .env 文件")


def ask(query: str, conversation_id: str = "") -> tuple[str, str]:
    url = f"{BASE_URL}/chat-messages"
    payload = {
        "inputs": {},
        "query": query,
        "response_mode": "blocking",
        "conversation_id": conversation_id,
        "user": "local-cli-user",
    }
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    response = requests.post(url, headers=headers, json=payload, timeout=120)
    if not response.ok:
        raise RuntimeError(f"HTTP {response.status_code}: {response.text[:300]}")
    data = response.json()
    return data.get("answer", ""), data.get("conversation_id", conversation_id)


def main() -> None:
    conversation_id = ""
    print("输入 exit 退出")
    while True:
        query = input("\n你：").strip()
        if query.lower() in {"exit", "quit"}:
            break
        if not query:
            continue
        start = time.perf_counter()
        try:
            answer, conversation_id = ask(query, conversation_id)
        except requests.RequestException as exc:
            print(f"网络错误：{exc}")
            continue
        except Exception as exc:
            print(f"调用失败：{exc}")
            continue
        elapsed = time.perf_counter() - start
        print(f"助手：{answer}")
        print(f"[耗时 {elapsed:.2f}s | conversation_id={conversation_id}]")


if __name__ == "__main__":
    main()
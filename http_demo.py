import json
from typing import Any
import requests

GITHUB_EVENTS_URL = "https://api.github.com/events"


def fetch_github_events(
    url: str = GITHUB_EVENTS_URL,
    per_page: int = 3,
    timeout: float = 10.0,
) -> dict[str, Any]:
    """调用公开 REST API 获取事件流，并返回结构化结果。"""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-first-2-weeks-learner/1.0",
    }
    params = {"per_page": per_page}

    try:
        resp = requests.get(url, headers=headers, params=params, timeout=timeout)
        resp.raise_for_status()  # 4xx/5xx 会抛 requests.HTTPError
    except requests.Timeout:
        return {"ok": False, "error": f"请求超时（>{timeout}s）"}
    except requests.ConnectionError:
        return {"ok": False, "error": "网络连接失败或被重置，请检查网络/代理"}
    except requests.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else "unknown"
        return {"ok": False, "error": f"HTTP 错误，状态码: {status}"}
    except requests.RequestException as exc:
        return {"ok": False, "error": f"请求异常: {exc}"}

    try:
        payload = resp.json()
    except ValueError:
        return {
            "ok": False,
            "status_code": resp.status_code,
            "error": "响应不是合法 JSON",
            "raw_preview": resp.text[:200],
        }

    return {
        "ok": True,
        "status_code": resp.status_code,
        "rate_limit_remaining": resp.headers.get("X-RateLimit-Remaining"),
        "count": len(payload) if isinstance(payload, list) else 1,
        "preview": payload[:1] if isinstance(payload, list) else payload,
    }


def post_json_example(url: str, data: dict[str, Any], timeout: float = 10.0) -> None:
    """POST JSON 示例（仅作语法演示，实际调用需按接口文档鉴权）。"""
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    resp = requests.post(url, headers=headers, json=data, timeout=timeout)
    print("POST status:", resp.status_code)
    print("POST body preview:", resp.text[:200])


def main() -> None:
    result = fetch_github_events(per_page=2)
    print("status_code:", result.get("status_code"))
    print("rate_limit_remaining:", result.get("rate_limit_remaining"))
    if not result["ok"]:
        print("调用失败:", result["error"])
        return

    print("返回条数:", result["count"])
    print(json.dumps(result["preview"], ensure_ascii=False, indent=2)[:400])


if __name__ == "__main__":
    main()
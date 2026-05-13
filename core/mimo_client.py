"""
MiMo API 客户端 - 封装小米 MiMo 大模型的调用逻辑
"""

import os
import json
import httpx
from typing import Optional, Generator


class MimoClient:
    """小米 MiMo 大模型 API 客户端"""

    def __init__(self, model: str = "mimo-v2-pro", api_key: Optional[str] = None):
        self.model = model
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")
        self.base_url = os.getenv("MIMO_API_BASE", "https://api.mimo.xiaomi.com/v1")
        self.timeout = 120

    def chat(self, messages: list, temperature: float = 0.7,
             max_tokens: int = 4096, tools: Optional[list] = None) -> str:
        """同步对话"""
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if tools:
            payload["tools"] = tools

        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(
                f"{self.base_url}/chat/completions",
                headers=self._headers(),
                json=payload,
            )
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]

    def chat_stream(self, messages: list, temperature: float = 0.7,
                    max_tokens: int = 4096) -> Generator[str, None, None]:
        """流式对话"""
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": True,
        }

        with httpx.Client(timeout=self.timeout) as client:
            with client.stream(
                "POST",
                f"{self.base_url}/chat/completions",
                headers=self._headers(),
                json=payload,
            ) as resp:
                resp.raise_for_status()
                for line in resp.iter_lines():
                    if line.startswith("data: ") and line != "data: [DONE]":
                        chunk = json.loads(line[6:])
                        delta = chunk["choices"][0].get("delta", {})
                        if "content" in delta:
                            yield delta["content"]

    def _headers(self) -> dict:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

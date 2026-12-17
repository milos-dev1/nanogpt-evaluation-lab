"""Minimal NanoGPT chat-completions client."""

import httpx


class NanoGPTClient:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        timeout: float = 60.0,
    ):
        if not api_key:
            raise ValueError("NANOGPT_API_KEY is missing. Add it to your .env file.")

        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

    def answer(self, question: str) -> str:
        """Return one model answer; scoring is handled by the evaluator."""
        response = httpx.post(
            f"{self.base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": self.model,
                "messages": [{"role": "user", "content": question}],
                # Temperature zero reduces sampling variation for this baseline.
                # It does not guarantee identical outputs across model updates.
                "temperature": 0,
            },
            timeout=self.timeout,
        )
        response.raise_for_status()

        try:
            payload = response.json()
            answer = payload["choices"][0]["message"]["content"]
            if not isinstance(answer, str) or not answer.strip():
                raise ValueError("NanoGPT returned an empty response.")
            return answer.strip()
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError(
                "NanoGPT returned an unexpected chat-completions response."
            ) from exc

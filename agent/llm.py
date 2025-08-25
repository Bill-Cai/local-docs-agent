import requests


class DeepSeekLLM:
    def __init__(self, api_url, api_key, logger=None):
        self.api_url = api_url
        self.api_key = api_key
        self.logger = logger

    def chat(self, prompt):
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': f'Bearer {self.api_key}'
        }
        payload = {
            "messages": [
                {
                    "content": "You are a helpful assistant",
                    "role": "system"
                },
                {
                    "content": prompt,
                    "role": "user"
                }
            ],
            "model": "deepseek-chat",
            "frequency_penalty": 0,
            "max_tokens": 8192,
            "presence_penalty": 0,
            "response_format": {
                "type": "text"
            },
            "stop": None,
            "stream": False,
            "stream_options": None,
            "temperature": 1,
            "top_p": 1,
            "tools": None,
            "tool_choice": "none",
            "logprobs": False,
            "top_logprobs": None
        }
        response = requests.post(self.api_url, headers=headers, json=payload)
        self.logger.info(f"DeepSeek API 原始响应：{response.text}")
        try:
            result = response.json()
        except Exception as e:
            raise RuntimeError(
                f"DeepSeek API 响应不是合法JSON: {e}\n原始响应: {response.text}")

        return result.get("choices", [{}])[0].get("message", {}).get("content", "")

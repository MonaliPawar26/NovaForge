"""
BedrockClient – Reusable client for Amazon Nova via Bedrock.
Handles connection, configurable temperature, errors, and retries.
"""
import json
import time
import boto3
from botocore.config import Config

from config import get_settings


class BedrockClient:
    """Reusable Bedrock client for Amazon Nova Pro."""

    def __init__(
        self,
        region: str | None = None,
        model_id: str | None = None,
        max_retries: int = 2,
        timeout: int = 120,
    ):
        settings = get_settings()
        self.region = region or settings.aws_region
        self.model_id = model_id or settings.bedrock_model_id
        self.max_retries = max_retries
        self.timeout = timeout
        self._client = None

    def _get_client(self):
        """Create or return cached Bedrock runtime client."""
        if self._client is None:
            settings = get_settings()
            session_kwargs = {"region_name": self.region}
            if settings.aws_access_key_id and settings.aws_secret_access_key:
                session_kwargs["aws_access_key_id"] = settings.aws_access_key_id
                session_kwargs["aws_secret_access_key"] = settings.aws_secret_access_key

            self._client = boto3.client(
                "bedrock-runtime",
                **session_kwargs,
                config=Config(
                    connect_timeout=self.timeout,
                    read_timeout=self.timeout,
                    retries={"max_attempts": 1, "mode": "standard"},
                ),
            )
        return self._client

    def invoke(
        self,
        prompt: str,
        system_prompt: str | None = None,
        max_tokens: int = 4096,
        temperature: float = 0.7,
        top_p: float = 0.9,
    ) -> str:
        """
        Invoke Amazon Nova model.

        Args:
            prompt: User prompt
            system_prompt: Optional system instructions
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature (0-1)
            top_p: Top-p sampling

        Returns:
            Generated text response
        """
        messages = [{"role": "user", "content": [{"text": prompt}]}]
        body = {
            "schemaVersion": "messages-v1",
            "messages": messages,
            "inferenceConfig": {
                "maxTokens": max_tokens,
                "temperature": temperature,
                "topP": top_p,
            },
        }
        if system_prompt:
            body["system"] = [{"text": system_prompt}]

        last_error = None
        for attempt in range(self.max_retries + 1):
            try:
                client = self._get_client()
                response = client.invoke_model(
                    modelId=self.model_id,
                    contentType="application/json",
                    accept="application/json",
                    body=json.dumps(body),
                )
                return self._parse_response(response)
            except Exception as e:
                last_error = e
                if attempt < self.max_retries:
                    time.sleep(2 ** attempt)
                else:
                    raise RuntimeError(f"Bedrock invocation failed: {str(e)}") from last_error

    def _parse_response(self, response) -> str:
        """Parse Nova response body."""
        response_body = json.loads(response["body"].read())
        output = response_body.get("output", {})
        if isinstance(output, dict):
            msg = output.get("message", {})
            content = msg.get("content", [])
            if content and isinstance(content[0], dict):
                return content[0].get("text", "")
        if "outputText" in response_body:
            return response_body["outputText"]
        if "generation" in response_body:
            return response_body["generation"]
        return str(response_body)


# Backward compatibility
def invoke_nova(
    prompt: str,
    system_prompt: str | None = None,
    max_tokens: int = 4096,
    temperature: float = 0.7,
) -> str:
    """Convenience function for invoke_nova."""
    client = BedrockClient()
    return client.invoke(prompt, system_prompt, max_tokens, temperature)

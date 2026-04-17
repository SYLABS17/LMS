from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from src.config.settings import settings


class FoundryClient:
    def __init__(self) -> None:
        self._client = AIProjectClient(
            endpoint=settings.azure_ai_project_endpoint,
            credential=DefaultAzureCredential(),
            api_version=settings.azure_ai_api_version,
        )
        self._agent_id = settings.azure_ai_agent_id

    def query(self, prompt: str) -> str:
        agents = self._client.agents
        thread = agents.threads.create()
        agents.messages.create(thread_id=thread.id, role="user", content=prompt)
        run = agents.runs.create_and_process(
            thread_id=thread.id,
            agent_id=self._agent_id,
        )
        if run.status == "failed":
            raise RuntimeError(f"Agent run failed: {run.last_error}")

        messages = agents.messages.list(thread_id=thread.id)
        for msg in messages:
            if msg.role == "assistant" and msg.text_messages:
                return msg.text_messages[-1].text.value
        return ""

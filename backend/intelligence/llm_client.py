from abc import ABC, abstractmethod


class LLMProvider(ABC):
    """
    Provider-independent interface for structured LLM calls.
    """

    @abstractmethod
    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        """
        Generate a response from the model.

        The response should contain JSON that can
        subsequently be validated by our schema.
        """
        raise NotImplementedError
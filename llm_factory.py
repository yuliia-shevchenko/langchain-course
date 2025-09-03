from openai_provider import OpenAIProvider
from ollama_provider import OllamaProvider
from llm_provider import LLMProvider

class LLMFactory:
    def create_provider(self, model: str) -> LLMProvider:
        provider = None
        
        if "gpt-" in model:
            provider = OpenAIProvider()
        else:
            provider = OllamaProvider()
            
        return provider
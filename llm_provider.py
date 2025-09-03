from abc import ABC, abstractmethod

class LLMProvider(ABC):
    @abstractmethod
    def create_llm(self, model: str, temperature: float):
        pass
    
    @abstractmethod
    def calculate_tokens(self, metadata: dict, input_price_per1K: float, output_price_per1K: float):
        pass
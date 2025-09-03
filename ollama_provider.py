from langchain_ollama import ChatOllama
from llm_provider import LLMProvider

class OllamaProvider(LLMProvider):
    def create_llm(self, model: str, temperature: float):
        return ChatOllama(temperature=temperature, model=model)
    
    def calculate_tokens(self, metadata: dict, input_price_per1K: float, output_price_per1K: float):
        input_price = input_price_per1K * (metadata["prompt_eval_count"] / 1000)
        output_price = output_price_per1K * (metadata["eval_count"] / 1000)
        print(f"Input token price: {round(input_price,7)} $\nOutput token price:{round(output_price,7)} $\nTotal:             {round(input_price+output_price,7)} $")
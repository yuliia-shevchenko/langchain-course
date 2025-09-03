from langchain_openai import ChatOpenAI
from llm_provider import LLMProvider

class OpenAIProvider(LLMProvider):
    def create_llm(self, model: str, temperature: float):
        return ChatOpenAI(temperature=temperature, model=model)
    
    def calculate_tokens(self, metadata: dict, input_price_per1K: float, output_price_per1K: float):
        input_price = input_price_per1K * (metadata["token_usage"]['prompt_tokens'] / 1000)
        output_price = output_price_per1K * (metadata["token_usage"]['completion_tokens'] / 1000)
        print(f"Input token price: {input_price} $\nOutput token price:{output_price} $\nTotal:             {input_price+output_price} $")
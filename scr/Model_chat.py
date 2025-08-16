

from langchain_openai import ChatOpenAI


class Model_Chat():
    
    def __init__(self, model_name:str, url_model:str,temperature:float,api_key:str, *args, **kwargs):
        self.name=model_name
        self.base_url=url_model
        self.temperature=temperature
        self.api_key_user=api_key
    
    def model_intance(self):
        chatModel = ChatOpenAI (
                model=self.name,
                base_url=self.base_url,
                temperature=self.temperature,
                api_key=self.api_key_user
        )
        return chatModel


    
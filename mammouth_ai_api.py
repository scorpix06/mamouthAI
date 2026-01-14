import requests

class mammouthAI():
    """ Unofficial Mammouth AI API Wrapper """
    def __init__(self, api_token, base_url="https://api.mammouth.ai/v1/"):

        self.api_token = api_token
        self.base_url = base_url
        self.headers = {
            "Authorization": "Bearer " + self.api_token ,
            "Content-Type": "application/json"
            }

    def completions(self, model, prompt):

        url = self.base_url + "chat/completions"
        data = {
        "model": model,
        "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
                    ]
        }
        response = requests.post(url, headers=self.headers, json=data).json()
        #print(response["choices"][0]["message"]["content"])
        
        return response
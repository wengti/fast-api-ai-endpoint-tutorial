from google import genai
from ai.base import AIPlatform


class Gemini(AIPlatform):

    def __init__(
        self,
        system_prompt: str = None,
        model_name: str = "gemini-2.5-flash",
    ):
        super().__init__()
        self.system_prompt = system_prompt
        self.model_name = model_name
        self.client = genai.Client()

    def chat(self, prompt: str) -> str:
        contents = prompt
        if self.system_prompt:
            contents = f"{self.system_prompt}\n\n{contents}"

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=contents,
        )
        return response.text

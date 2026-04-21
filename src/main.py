import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

from ai.gemini import Gemini
from prompts.load_system_prompt import load_system_prompt


app = FastAPI()

""" Pydantic Model """


class ChatRequest(BaseModel):
    prompt: str


class ChatResponse(BaseModel):
    response: str


""" Initialize AI models """
load_dotenv()
system_prompt = load_system_prompt()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set.")
ai_platform = Gemini(
    system_prompt=system_prompt,
    model_name="gemini-2.5-flash",
)


"""API Route"""


@app.get("/")
def root():
    return {"message": "The API is running"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    chat_response = ai_platform.chat(request.prompt)
    return ChatResponse(response=chat_response)
